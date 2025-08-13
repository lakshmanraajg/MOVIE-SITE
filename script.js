// Tab Navigation Functionality
document.addEventListener('DOMContentLoaded', function() {
    // Tab switching
    const tabButtons = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');

    tabButtons.forEach(button => {
        button.addEventListener('click', () => {
            const targetTab = button.getAttribute('data-tab');
            
            // Remove active class from all tabs and buttons
            tabButtons.forEach(btn => btn.classList.remove('active'));
            tabContents.forEach(content => content.classList.remove('active'));
            
            // Add active class to clicked tab and corresponding content
            button.classList.add('active');
            document.getElementById(targetTab).classList.add('active');
        });
    });

    // Floating Action Button Functionality
    const fab = document.getElementById('fab');
    const fabMenu = document.getElementById('fabMenu');
    let isFabMenuOpen = false;

    fab.addEventListener('click', () => {
        isFabMenuOpen = !isFabMenuOpen;
        fabMenu.classList.toggle('active');
        
        // Rotate the plus icon when menu is open
        const plusIcon = fab.querySelector('i');
        if (isFabMenuOpen) {
            plusIcon.style.transform = 'rotate(45deg)';
        } else {
            plusIcon.style.transform = 'rotate(0deg)';
        }
    });

    // Close FAB menu when clicking outside
    document.addEventListener('click', (e) => {
        if (!fab.contains(e.target) && !fabMenu.contains(e.target)) {
            fabMenu.classList.remove('active');
            isFabMenuOpen = false;
            const plusIcon = fab.querySelector('i');
            plusIcon.style.transform = 'rotate(0deg)';
        }
    });

    // FAB menu item actions
    const fabItems = document.querySelectorAll('.fab-item');
    fabItems.forEach(item => {
        item.addEventListener('click', (e) => {
            e.stopPropagation();
            const action = item.getAttribute('title');
            console.log(`Action: ${action}`);
            
            // Close menu after action
            fabMenu.classList.remove('active');
            isFabMenuOpen = false;
            const plusIcon = fab.querySelector('i');
            plusIcon.style.transform = 'rotate(0deg)';
            
            // Show notification
            showNotification(`${action} clicked!`);
        });
    });

    // Filter chips functionality
    const filterChips = document.querySelectorAll('.filter-chip');
    filterChips.forEach(chip => {
        chip.addEventListener('click', () => {
            // Remove active class from all chips in the same group
            const chipGroup = chip.closest('.filter-chips, .activity-filters');
            if (chipGroup) {
                chipGroup.querySelectorAll('.filter-chip').forEach(c => c.classList.remove('active'));
            }
            
            // Add active class to clicked chip
            chip.classList.add('active');
            
            // Here you would typically filter the content based on the selected filter
            const filterType = chip.textContent.toLowerCase();
            console.log(`Filtering by: ${filterType}`);
        });
    });

    // Quick action buttons in header
    const actionButtons = document.querySelectorAll('.action-btn');
    actionButtons.forEach(button => {
        button.addEventListener('click', () => {
            const action = button.getAttribute('title');
            console.log(`Quick action: ${action}`);
            showNotification(`${action} action triggered!`);
        });
    });

    // Contact action buttons
    const contactButtons = document.querySelectorAll('.contact-btn, .quick-action-btn');
    contactButtons.forEach(button => {
        button.addEventListener('click', (e) => {
            e.stopPropagation();
            const action = button.getAttribute('title');
            console.log(`Contact action: ${action}`);
            showNotification(`${action} action for contact!`);
        });
    });

    // Add buttons functionality
    const addButtons = document.querySelectorAll('.add-btn');
    addButtons.forEach(button => {
        button.addEventListener('click', () => {
            const buttonText = button.textContent.trim();
            console.log(`Add action: ${buttonText}`);
            showNotification(`${buttonText} form opened!`);
        });
    });

    // Table action icons
    const actionIcons = document.querySelectorAll('.action-icon');
    actionIcons.forEach(icon => {
        icon.addEventListener('click', (e) => {
            e.stopPropagation();
            const action = icon.getAttribute('title');
            console.log(`Table action: ${action}`);
            showNotification(`${action} action performed!`);
        });
    });

    // Job items click functionality
    const jobItems = document.querySelectorAll('.job-item');
    jobItems.forEach(item => {
        item.addEventListener('click', () => {
            const jobTitle = item.querySelector('h3').textContent;
            console.log(`Job selected: ${jobTitle}`);
            showNotification(`Opening job details for: ${jobTitle}`);
        });
    });

    // Task items click functionality
    const taskItems = document.querySelectorAll('.task-item');
    taskItems.forEach(item => {
        item.addEventListener('click', () => {
            const taskTitle = item.querySelector('h4').textContent;
            console.log(`Task selected: ${taskTitle}`);
            showNotification(`Opening task details for: ${taskTitle}`);
        });
    });

    // Contact items click functionality
    const contactItems = document.querySelectorAll('.contact-item, .contact-card');
    contactItems.forEach(item => {
        item.addEventListener('click', (e) => {
            // Don't trigger if clicking on action buttons
            if (e.target.closest('.contact-btn, .quick-action-btn')) {
                return;
            }
            
            const contactName = item.querySelector('h4, h3').textContent;
            console.log(`Contact selected: ${contactName}`);
            showNotification(`Opening contact details for: ${contactName}`);
        });
    });

    // Candidate cards click functionality
    const candidateCards = document.querySelectorAll('.candidate-card');
    candidateCards.forEach(card => {
        card.addEventListener('click', () => {
            const candidateName = card.querySelector('h3').textContent;
            console.log(`Candidate selected: ${candidateName}`);
            showNotification(`Opening candidate details for: ${candidateName}`);
        });
    });

    // Note cards click functionality
    const noteCards = document.querySelectorAll('.note-card');
    noteCards.forEach(card => {
        card.addEventListener('click', () => {
            const noteContent = card.querySelector('p').textContent.substring(0, 50) + '...';
            console.log(`Note selected: ${noteContent}`);
            showNotification(`Opening note details`);
        });
    });

    // Activity items click functionality
    const activityItems = document.querySelectorAll('.activity-item, .activity-item-full');
    activityItems.forEach(item => {
        item.addEventListener('click', () => {
            const activityTitle = item.querySelector('h4').textContent;
            console.log(`Activity selected: ${activityTitle}`);
            showNotification(`Opening activity details for: ${activityTitle}`);
        });
    });

    // Company info links
    const companyLinks = document.querySelectorAll('.info-content a');
    companyLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const linkText = link.textContent;
            console.log(`Company link clicked: ${linkText}`);
            showNotification(`Opening: ${linkText}`);
        });
    });

    // Status badges hover effect
    const statusBadges = document.querySelectorAll('.status-badge, .priority-badge, .candidate-status');
    statusBadges.forEach(badge => {
        badge.addEventListener('mouseenter', () => {
            badge.style.transform = 'scale(1.05)';
        });
        
        badge.addEventListener('mouseleave', () => {
            badge.style.transform = 'scale(1)';
        });
    });

    // Smooth scrolling for long content
    const smoothScroll = (target) => {
        target.scrollIntoView({
            behavior: 'smooth',
            block: 'start'
        });
    };

    // Add smooth scrolling to all internal links
    const internalLinks = document.querySelectorAll('a[href^="#"]');
    internalLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const targetId = link.getAttribute('href').substring(1);
            const targetElement = document.getElementById(targetId);
            if (targetElement) {
                smoothScroll(targetElement);
            }
        });
    });

    // Keyboard navigation support
    document.addEventListener('keydown', (e) => {
        // ESC key closes FAB menu
        if (e.key === 'Escape' && isFabMenuOpen) {
            fabMenu.classList.remove('active');
            isFabMenuOpen = false;
            const plusIcon = fab.querySelector('i');
            plusIcon.style.transform = 'rotate(0deg)';
        }
        
        // Tab key navigation for accessibility
        if (e.key === 'Tab') {
            document.body.classList.add('keyboard-navigation');
        }
    });

    // Mouse navigation removes keyboard navigation class
    document.addEventListener('mousedown', () => {
        document.body.classList.remove('keyboard-navigation');
    });

    // Notification system
    function showNotification(message) {
        // Create notification element
        const notification = document.createElement('div');
        notification.className = 'notification';
        notification.textContent = message;
        
        // Style the notification
        notification.style.cssText = `
            position: fixed;
            top: 100px;
            right: 24px;
            background: #0052CC;
            color: white;
            padding: 12px 20px;
            border-radius: 6px;
            font-size: 14px;
            font-weight: 500;
            z-index: 10000;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
            transform: translateX(100%);
            transition: transform 0.3s ease;
        `;
        
        // Add to page
        document.body.appendChild(notification);
        
        // Animate in
        setTimeout(() => {
            notification.style.transform = 'translateX(0)';
        }, 100);
        
        // Remove after 3 seconds
        setTimeout(() => {
            notification.style.transform = 'translateX(100%)';
            setTimeout(() => {
                if (notification.parentNode) {
                    notification.parentNode.removeChild(notification);
                }
            }, 300);
        }, 3000);
    }

    // Add loading states to buttons
    function addLoadingState(button) {
        const originalText = button.innerHTML;
        button.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Loading...';
        button.disabled = true;
        
        return () => {
            button.innerHTML = originalText;
            button.disabled = false;
        };
    }

    // Simulate loading for add buttons
    addButtons.forEach(button => {
        button.addEventListener('click', () => {
            const resetLoading = addLoadingState(button);
            setTimeout(resetLoading, 1500);
        });
    });

    // Add hover effects for better UX
    const interactiveElements = document.querySelectorAll('.card, .job-item, .task-item, .contact-item, .candidate-card, .note-card');
    interactiveElements.forEach(element => {
        element.addEventListener('mouseenter', () => {
            element.style.transform = 'translateY(-2px)';
            element.style.boxShadow = '0 4px 12px rgba(0, 0, 0, 0.15)';
        });
        
        element.addEventListener('mouseleave', () => {
            element.style.transform = 'translateY(0)';
            element.style.boxShadow = '';
        });
    });

    // Initialize tooltips for better UX
    const tooltipElements = document.querySelectorAll('[title]');
    tooltipElements.forEach(element => {
        element.addEventListener('mouseenter', (e) => {
            const tooltip = document.createElement('div');
            tooltip.className = 'tooltip';
            tooltip.textContent = element.getAttribute('title');
            tooltip.style.cssText = `
                position: absolute;
                background: #1F2937;
                color: white;
                padding: 6px 10px;
                border-radius: 4px;
                font-size: 12px;
                z-index: 10000;
                pointer-events: none;
                white-space: nowrap;
            `;
            
            document.body.appendChild(tooltip);
            
            const rect = element.getBoundingClientRect();
            tooltip.style.left = rect.left + (rect.width / 2) - (tooltip.offsetWidth / 2) + 'px';
            tooltip.style.top = rect.top - tooltip.offsetHeight - 8 + 'px';
        });
        
        element.addEventListener('mouseleave', () => {
            const tooltip = document.querySelector('.tooltip');
            if (tooltip) {
                tooltip.remove();
            }
        });
    });

    console.log('Company Profile Page initialized successfully!');
});