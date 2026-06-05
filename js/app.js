// Application State
const app = {
    questions: [],
    notes: [],
    cheatSheet: [],
    session: {
        mode: null, // 'practice', 'quiz', 'exam'
        questions: [],
        currentIndex: 0,
        answers: {}, // questionId: selectedOptionId
        startTime: null,
        timerInterval: null,
        isSubmitted: false
    },
    userStats: {
        examsTaken: 0,
        totalQuestions: 0,
        correctAnswers: 0,
        topicStats: {} // topic: { correct: 0, total: 0 }
    },
    
    init() {
        this.bindEvents();
        this.loadStats();
        this.loadData().then(() => {
            this.navigate('home');
            this.populateTopics();
        });
    },

    bindEvents() {
        document.getElementById('theme-toggle').addEventListener('click', () => {
            const html = document.documentElement;
            const currentTheme = html.getAttribute('data-theme');
            html.setAttribute('data-theme', currentTheme === 'dark' ? 'light' : 'dark');
            const icon = document.querySelector('#theme-toggle i');
            icon.className = currentTheme === 'dark' ? 'fa-solid fa-moon' : 'fa-solid fa-sun';
        });

        document.getElementById('select-all-topics').addEventListener('click', (e) => {
            const checkboxes = document.querySelectorAll('.topic-cb');
            const allChecked = Array.from(checkboxes).every(cb => cb.checked);
            checkboxes.forEach(cb => cb.checked = !allChecked);
            e.target.innerText = allChecked ? 'Select All' : 'Deselect All';
        });
    },

    async loadData() {
        this.showView('loader');
        try {
            // Because we are running locally without a server potentially, we might use JS files or JSON.
            // Assuming the python script will output to data/questions.json
            const qRes = await fetch('data/questions.json');
            const nRes = await fetch('data/notes.json');
            
            if (!qRes.ok || !nRes.ok) throw new Error("Data fetch failed");
            
            this.questions = await qRes.json();
            const notesData = await nRes.json();
            this.notes = notesData.notes;
            this.cheatSheet = notesData.cheatSheet;
            
            this.renderCheatSheet();
            this.renderNotesTOC();
        } catch (e) {
            console.error("Failed to load data via fetch. Please ensure you are running a local server.", e);
            document.getElementById('loader-view').innerHTML = `
                <div class="glass-panel text-center" style="padding:2rem;">
                    <h2 class="text-danger">Error Loading Data</h2>
                    <p>Please run a local server (e.g. <code>python -m http.server</code> or <code>npx serve</code>) to fetch JSON files.</p>
                </div>
            `;
        }
    },

    loadStats() {
        const stats = localStorage.getItem('dsaStats');
        if (stats) {
            this.userStats = JSON.parse(stats);
        }
    },

    saveStats() {
        localStorage.setItem('dsaStats', JSON.stringify(this.userStats));
        this.updateDashboard();
    },

    showView(viewId) {
        document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
        document.getElementById(viewId + '-view').classList.add('active');
        window.scrollTo(0,0);
    },

    navigate(viewId) {
        if (this.session.mode && !this.session.isSubmitted && ['home', 'dashboard', 'notes', 'cheat-sheet'].includes(viewId)) {
            if(!confirm("Are you sure you want to leave? Your current progress will be lost.")) return;
            this.endSession();
        }
        
        if (viewId === 'dashboard') this.updateDashboard();
        
        this.showView(viewId);
    },

    populateTopics() {
        const topics = [...new Set(this.questions.map(q => q.topic))].sort();
        const container = document.getElementById('topic-checkboxes');
        container.innerHTML = '';
        topics.forEach(t => {
            const label = document.createElement('label');
            label.className = 'checkbox-item';
            label.innerHTML = `
                <input type="checkbox" class="topic-cb" value="${t}" checked>
                <span>${t}</span>
            `;
            container.appendChild(label);
        });
    },

    setupMode(mode) {
        this.session.mode = mode;
        if (mode === 'practice') {
            this.navigate('setup');
        } else if (mode === 'quiz') {
            // Random 20 questions
            this.startSession(this.getRandomQuestions(20));
        } else if (mode === 'exam') {
            // 100 questions
            this.startSession(this.getRandomQuestions(100));
        }
    },

    startPractice() {
        const selectedTopics = Array.from(document.querySelectorAll('.topic-cb:checked')).map(cb => cb.value);
        if (selectedTopics.length === 0) {
            alert('Please select at least one topic.');
            return;
        }
        let pool = this.questions.filter(q => selectedTopics.includes(q.topic));
        this.startSession(this.shuffleArray(pool));
    },

    getRandomQuestions(count) {
        return this.shuffleArray([...this.questions]).slice(0, count);
    },

    shuffleArray(arr) {
        for (let i = arr.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            [arr[i], arr[j]] = [arr[j], arr[i]];
        }
        return arr;
    },

    startSession(questionList) {
        if(questionList.length === 0) {
            alert("No questions found for the selected criteria.");
            return;
        }
        this.session.questions = questionList;
        this.session.currentIndex = 0;
        this.session.answers = {};
        this.session.isSubmitted = false;
        this.session.startTime = Date.now();
        
        document.getElementById('quiz-mode-badge').innerText = this.session.mode.toUpperCase();
        
        if (this.session.mode !== 'practice') {
            this.startTimer();
            document.getElementById('quiz-timer').style.display = 'inline';
        } else {
            document.getElementById('quiz-timer').style.display = 'none';
        }

        this.navigate('quiz');
        this.renderQuestion();
    },

    startTimer() {
        const timerEl = document.getElementById('quiz-timer');
        clearInterval(this.session.timerInterval);
        this.session.timerInterval = setInterval(() => {
            const elapsed = Math.floor((Date.now() - this.session.startTime) / 1000);
            const m = Math.floor(elapsed / 60).toString().padStart(2, '0');
            const s = (elapsed % 60).toString().padStart(2, '0');
            timerEl.innerHTML = `<i class="fa-solid fa-clock"></i> ${m}:${s}`;
        }, 1000);
    },

    renderQuestion() {
        const qIndex = this.session.currentIndex;
        const q = this.session.questions[qIndex];
        
        document.getElementById('question-counter').innerText = `Question ${qIndex + 1} of ${this.session.questions.length}`;
        document.getElementById('progress-fill').style.width = `${((qIndex + 1) / this.session.questions.length) * 100}%`;
        
        document.getElementById('q-topic').innerText = q.topic;
        document.getElementById('q-difficulty').innerText = q.difficulty;
        document.getElementById('q-difficulty').className = `badge diff-badge ${q.difficulty.toLowerCase()}`;
        
        document.getElementById('question-text').innerText = q.question;
        
        const codeContainer = document.getElementById('code-snippet-container');
        if (q.codeSnippet) {
            document.getElementById('code-snippet').innerText = q.codeSnippet;
            codeContainer.style.display = 'block';
        } else {
            codeContainer.style.display = 'none';
        }

        const optionsContainer = document.getElementById('options-container');
        optionsContainer.innerHTML = '';
        
        // Options are already shuffled if we want, but let's just render them. 
        // We shouldn't shuffle the fixed A,B,C,D if they are explicitly part of the question logic.
        // Assuming options is an array: [{id: 'A', text: '...'}, ...]
        q.options.forEach(opt => {
            const btn = document.createElement('button');
            btn.className = 'option-btn glass-panel';
            btn.innerHTML = `<span style="font-weight:bold; color:var(--primary)">${opt.id}.</span> ${opt.text}`;
            
            if (this.session.answers[q.id] === opt.id) {
                btn.classList.add('selected');
            }

            if (this.session.mode === 'practice' && this.session.answers[q.id]) {
                btn.disabled = true;
                if (opt.id === q.correctAnswer) btn.classList.add('correct');
                else if (this.session.answers[q.id] === opt.id) btn.classList.add('wrong');
            }

            btn.onclick = () => this.selectOption(q.id, opt.id, btn);
            optionsContainer.appendChild(btn);
        });

        // Controls
        document.getElementById('btn-prev').disabled = qIndex === 0;
        
        const isLast = qIndex === this.session.questions.length - 1;
        document.getElementById('btn-next').style.display = isLast ? 'none' : 'inline-flex';
        document.getElementById('btn-submit').style.display = isLast ? 'inline-flex' : 'none';
    },

    selectOption(qId, optId, btnNode) {
        if (this.session.mode === 'practice' && this.session.answers[qId]) return; // locked in practice

        this.session.answers[qId] = optId;
        
        const container = document.getElementById('options-container');
        
        if (this.session.mode === 'practice') {
            const q = this.session.questions.find(x => x.id === qId);
            Array.from(container.children).forEach(b => b.disabled = true);
            if (optId === q.correctAnswer) {
                btnNode.classList.add('correct');
            } else {
                btnNode.classList.add('wrong');
                // find correct and highlight
                Array.from(container.children).forEach(b => {
                    if(b.innerText.startsWith(q.correctAnswer)) b.classList.add('correct');
                });
            }
            // Show explanation
            const expl = document.createElement('div');
            expl.className = 'review-explanation';
            expl.innerHTML = `<strong>Explanation:</strong> ${q.explanation}`;
            container.appendChild(expl);
        } else {
            Array.from(container.children).forEach(b => b.classList.remove('selected'));
            btnNode.classList.add('selected');
        }
    },

    nextQuestion() {
        if (this.session.currentIndex < this.session.questions.length - 1) {
            this.session.currentIndex++;
            this.renderQuestion();
        }
    },

    prevQuestion() {
        if (this.session.currentIndex > 0) {
            this.session.currentIndex--;
            this.renderQuestion();
        }
    },

    submitExam() {
        if(this.session.mode !== 'practice') {
            const answered = Object.keys(this.session.answers).length;
            if(answered < this.session.questions.length) {
                if(!confirm(`You have only answered ${answered} of ${this.session.questions.length} questions. Submit anyway?`)) return;
            }
        }
        
        clearInterval(this.session.timerInterval);
        this.session.isSubmitted = true;
        this.calculateResults();
        this.navigate('results');
    },

    calculateResults() {
        let correct = 0;
        let incorrect = 0;
        let unanswered = 0;
        const topicBreakdown = {};

        this.session.questions.forEach(q => {
            if (!topicBreakdown[q.topic]) {
                topicBreakdown[q.topic] = { total: 0, correct: 0 };
            }
            topicBreakdown[q.topic].total++;

            const ans = this.session.answers[q.id];
            if (!ans) {
                unanswered++;
            } else if (ans === q.correctAnswer) {
                correct++;
                topicBreakdown[q.topic].correct++;
                
                // global stats update
                if(!this.userStats.topicStats[q.topic]) this.userStats.topicStats[q.topic] = { total: 0, correct: 0 };
                this.userStats.topicStats[q.topic].correct++;
            } else {
                incorrect++;
            }
            
            // global stats
            if(!this.userStats.topicStats[q.topic]) this.userStats.topicStats[q.topic] = { total: 0, correct: 0 };
            this.userStats.topicStats[q.topic].total++;
        });

        this.userStats.examsTaken++;
        this.userStats.totalQuestions += this.session.questions.length;
        this.userStats.correctAnswers += correct;
        this.saveStats();

        const percentage = Math.round((correct / this.session.questions.length) * 100);
        
        // Update Results UI
        document.getElementById('res-correct').innerText = correct;
        document.getElementById('res-incorrect').innerText = incorrect;
        document.getElementById('res-unanswered').innerText = unanswered;
        document.getElementById('score-text').innerText = `${correct} / ${this.session.questions.length}`;
        document.getElementById('score-percentage').innerText = `${percentage}%`;
        
        const circle = document.getElementById('score-circle-path');
        circle.style.strokeDasharray = `${percentage}, 100`;
        if(percentage >= 80) circle.style.stroke = 'var(--success)';
        else if(percentage >= 50) circle.style.stroke = 'var(--warning)';
        else circle.style.stroke = 'var(--danger)';

        // Topic Breakdown UI
        const breakdownHtml = Object.entries(topicBreakdown).map(([topic, data]) => {
            const perc = Math.round((data.correct / data.total) * 100);
            return `
                <div class="topic-stat-row">
                    <span>${topic}</span>
                    <span>${data.correct}/${data.total} <strong class="${perc>=70?'text-success':'text-warning'}">(${perc}%)</strong></span>
                </div>
            `;
        }).join('');
        document.getElementById('results-topic-list').innerHTML = breakdownHtml;
    },

    reviewAnswers() {
        const container = document.getElementById('review-container');
        container.innerHTML = '';
        
        this.session.questions.forEach((q, idx) => {
            const userAns = this.session.answers[q.id];
            const isCorrect = userAns === q.correctAnswer;
            
            let html = `
                <div class="review-item glass-panel" style="border-left: 4px solid ${isCorrect ? 'var(--success)' : 'var(--danger)'}">
                    <div class="flex-between">
                        <span class="badge diff-badge ${q.difficulty.toLowerCase()}">${q.topic} - ${q.difficulty}</span>
                        <span>Q${idx+1}</span>
                    </div>
                    <h3 style="margin: 1rem 0;">${q.question}</h3>
            `;
            
            if(q.codeSnippet) {
                html += `<div class="code-container"><pre><code>${q.codeSnippet}</code></pre></div>`;
            }

            html += `<div class="options-grid">`;
            
            q.options.forEach(opt => {
                let cls = 'option-btn glass-panel';
                if(opt.id === q.correctAnswer) cls += ' correct';
                else if(userAns === opt.id) cls += ' wrong';
                
                html += `<div class="${cls}" style="cursor:default;"><span style="font-weight:bold">${opt.id}.</span> ${opt.text}</div>`;
            });

            html += `</div>
                <div class="review-explanation">
                    <strong>Explanation:</strong> ${q.explanation}
                </div>
            </div>`;
            
            container.innerHTML += html;
        });

        this.navigate('review');
    },

    updateDashboard() {
        document.getElementById('dash-exams').innerText = this.userStats.examsTaken;
        document.getElementById('dash-questions').innerText = this.userStats.totalQuestions;
        const acc = this.userStats.totalQuestions === 0 ? 0 : Math.round((this.userStats.correctAnswers / this.userStats.totalQuestions) * 100);
        document.getElementById('dash-accuracy').innerText = `${acc}%`;

        const tmContainer = document.getElementById('dash-topic-mastery');
        tmContainer.innerHTML = '';
        
        const topics = Object.entries(this.userStats.topicStats)
            .map(([topic, data]) => ({ topic, acc: Math.round((data.correct / data.total) * 100) }))
            .sort((a, b) => b.acc - a.acc);
            
        if(topics.length === 0) {
            tmContainer.innerHTML = '<p class="text-muted">Take some quizzes to see topic mastery.</p>';
        }

        topics.forEach(t => {
            tmContainer.innerHTML += `
                <div style="margin-bottom: 1rem;">
                    <div class="flex-between" style="margin-bottom:0.25rem;">
                        <span>${t.topic}</span>
                        <span class="${t.acc>=70?'text-success':t.acc>=50?'text-warning':'text-danger'}">${t.acc}%</span>
                    </div>
                    <div class="progress-bar" style="background: rgba(0,0,0,0.2);">
                        <div class="progress-fill" style="width: ${t.acc}%; background: ${t.acc>=70?'var(--success)':t.acc>=50?'var(--warning)':'var(--danger)'}"></div>
                    </div>
                </div>
            `;
        });
    },

    endSession() {
        clearInterval(this.session.timerInterval);
        this.session.mode = null;
    },

    renderCheatSheet() {
        const table = document.getElementById('cheat-table');
        let html = `
            <tr>
                <th>Data Structure / Algorithm</th>
                <th>Time (Average/Best)</th>
                <th>Time (Worst)</th>
                <th>Space</th>
            </tr>
        `;
        
        this.cheatSheet.forEach(item => {
            html += `
                <tr>
                    <td><strong>${item.name}</strong></td>
                    <td class="complexity-${item.avgTimeClass}">${item.avgTime}</td>
                    <td class="complexity-${item.worstTimeClass}">${item.worstTime}</td>
                    <td class="complexity-${item.spaceClass}">${item.space}</td>
                </tr>
            `;
        });
        table.innerHTML = html;
    },

    renderNotesTOC() {
        const toc = document.getElementById('notes-toc');
        toc.innerHTML = '';
        this.notes.forEach((note, i) => {
            const li = document.createElement('li');
            li.innerText = note.topic;
            li.onclick = () => {
                document.querySelectorAll('#notes-toc li').forEach(el => el.classList.remove('active'));
                li.classList.add('active');
                this.renderNoteContent(note);
            };
            toc.appendChild(li);
        });
    },

    renderNoteContent(note) {
        const area = document.getElementById('notes-content-area');
        
        let html = `<h2>${note.topic}</h2>`;
        
        if (note.definitions && note.definitions.length) {
            html += `<h3><i class="fa-solid fa-book-open"></i> Definitions & Concepts</h3><ul>`;
            note.definitions.forEach(d => html += `<li>${d}</li>`);
            html += `</ul>`;
        }
        
        if (note.important && note.important.length) {
            html += `<h3><i class="fa-solid fa-star text-warning"></i> Key Points</h3><ul>`;
            note.important.forEach(d => html += `<li>${d}</li>`);
            html += `</ul>`;
        }
        
        if (note.formulas && note.formulas.length) {
            html += `<h3><i class="fa-solid fa-calculator"></i> Formulas & Properties</h3><ul>`;
            note.formulas.forEach(d => html += `<li><code>${d}</code></li>`);
            html += `</ul>`;
        }

        if (note.traps && note.traps.length) {
            html += `<h3><i class="fa-solid fa-triangle-exclamation text-danger"></i> Common Exam Traps</h3><ul>`;
            note.traps.forEach(d => html += `<li>${d}</li>`);
            html += `</ul>`;
        }

        area.innerHTML = html;
    }
};

window.onload = () => app.init();
