(function() {
	const tabs = Array.from(document.querySelectorAll('.tab'));
	const panels = {
		overview: document.getElementById('tab-overview'),
		jobs: document.getElementById('tab-jobs'),
		contacts: document.getElementById('tab-contacts'),
		candidates: document.getElementById('tab-candidates'),
		activities: document.getElementById('tab-activities'),
		notes: document.getElementById('tab-notes')
	};

	tabs.forEach(tab => {
		tab.addEventListener('click', () => {
			const target = tab.getAttribute('data-tab');
			tabs.forEach(t => t.classList.remove('active'));
			tab.classList.add('active');
			Object.values(panels).forEach(p => p.classList.remove('is-visible'));
			panels[target].classList.add('is-visible');
			window.scrollTo({ top: 0, behavior: 'smooth' });
		});
	});

	const fab = document.querySelector('.fab');
	const fabBtn = document.querySelector('.fab-btn');
	fabBtn.addEventListener('click', () => {
		const open = fab.classList.toggle('open');
		fab.setAttribute('aria-expanded', String(open));
	});

	document.addEventListener('click', (e) => {
		if (!fab.contains(e.target)) {
			fab.classList.remove('open');
			fab.setAttribute('aria-expanded', 'false');
		}
	});
})();