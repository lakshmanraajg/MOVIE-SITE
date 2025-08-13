# Company Profile Page - High Fidelity Wireframe

A modern, responsive web application wireframe for a recruitment CRM company profile page, built with HTML, CSS, and JavaScript.

## 🎯 Overview

This project implements a high-fidelity wireframe for a company profile page with the following specifications:
- **Frame Size**: 1440px width × 1024px height (desktop app resolution)
- **Design System**: Modern, clean interface with Inter font family
- **Color Scheme**: Primary brand color #0052CC with supporting grays and semantic colors
- **Responsive**: Mobile-first approach with breakpoints for different screen sizes

## 🚀 Features

### 1. Sticky Header (80px height)
- Company logo (40×40px) with company name
- Quick action buttons: Log Call, Add Job, Send Email, Add Note
- Responsive design with proper spacing

### 2. Sticky Tabs Navigation (48px height)
- Six main sections: Overview, Jobs, Contacts, Candidates, Activities, Notes
- Active tab indication with underline and primary color
- Smooth transitions and hover effects

### 3. Overview Tab Layout
- **Left Column (960px)**: Open Jobs and Recent Activity cards
- **Right Column (400px)**: Company Info, Key Contacts, and Upcoming Tasks
- Grid layout with 24px gutter spacing

### 4. Interactive Components
- **Floating Action Button (FAB)**: 56×56px circle with expandable menu
- **Status Badges**: Color-coded for different states (Active, Pending, etc.)
- **Filter Chips**: Interactive filtering for activities and content
- **Hover Effects**: Subtle animations for better user experience

### 5. Additional Tabs
- **Jobs Tab**: Table layout with job listings and actions
- **Contacts Tab**: List view with contact details and quick actions
- **Candidates Tab**: Grid cards showing candidate information
- **Activities Tab**: Full timeline with date grouping
- **Notes Tab**: Sticky note-style layout

## 🎨 Design System

### Colors
- **Primary**: #0052CC (brand blue)
- **Background**: #F7F8FA (light gray)
- **Text Primary**: #1F2937 (dark gray)
- **Text Secondary**: #6B7280 (medium gray)
- **Borders**: #E5E7EB (light gray)

### Typography
- **Font Family**: Inter (with system font fallbacks)
- **Font Weights**: 400 (regular), 500 (medium), 600 (semibold), 700 (bold)
- **Sizes**: 12px, 14px, 16px, 18px, 20px, 24px

### Spacing
- **Base Unit**: 4px
- **Card Padding**: 16px
- **Section Gaps**: 24px
- **Component Gaps**: 8px, 12px, 16px

## 📱 Responsive Design

The application is fully responsive with breakpoints at:
- **Desktop**: 1200px+ (full layout)
- **Tablet**: 768px - 1199px (adjusted grid)
- **Mobile**: 480px - 767px (stacked layout)
- **Small Mobile**: <480px (optimized for small screens)

## 🛠️ Technical Implementation

### File Structure
```
├── index.html          # Main HTML structure
├── styles.css          # Complete CSS styling
├── script.js           # JavaScript functionality
└── README.md           # Project documentation
```

### Key Features
- **Semantic HTML5**: Proper structure and accessibility
- **CSS Grid & Flexbox**: Modern layout techniques
- **Vanilla JavaScript**: No dependencies, lightweight
- **Font Awesome Icons**: Comprehensive icon set
- **Google Fonts**: Inter font family

### Interactive Elements
- Tab switching with smooth transitions
- Floating action button with expandable menu
- Filter chips for content filtering
- Hover effects and animations
- Click handlers for all interactive elements
- Notification system for user feedback

## 🚀 Getting Started

### Prerequisites
- Modern web browser (Chrome, Firefox, Safari, Edge)
- No additional dependencies required

### Installation
1. Clone or download the project files
2. Open `index.html` in your web browser
3. The application will load immediately

### Development
To modify the application:
1. Edit `index.html` for structure changes
2. Modify `styles.css` for styling updates
3. Update `script.js` for functionality changes

## 🎯 Usage

### Navigation
- Click on tabs to switch between different sections
- Use the floating action button (bottom-right) to access quick actions
- Hover over elements to see tooltips and interactive states

### Interactions
- **Quick Actions**: Click header buttons for immediate actions
- **Add Buttons**: Click to open forms (simulated with notifications)
- **Filter Chips**: Click to filter content by type
- **Contact Actions**: Use call/email buttons for quick communication
- **Table Actions**: Edit/delete buttons for job management

### Keyboard Navigation
- **Tab**: Navigate between interactive elements
- **Enter/Space**: Activate buttons and links
- **Escape**: Close floating action menu

## 🔧 Customization

### Colors
Update the CSS custom properties in `styles.css`:
```css
:root {
    --primary-color: #0052CC;
    --background-color: #F7F8FA;
    --text-primary: #1F2937;
    --text-secondary: #6B7280;
}
```

### Content
- Replace placeholder text in `index.html`
- Update company information and contact details
- Modify job listings and candidate data

### Styling
- Adjust card heights and spacing in `styles.css`
- Modify border radius and shadows for different visual styles
- Update typography scales and font weights

## 📊 Browser Support

- **Chrome**: 60+
- **Firefox**: 55+
- **Safari**: 12+
- **Edge**: 79+

## 🤝 Contributing

1. Fork the project
2. Create a feature branch
3. Make your changes
4. Test across different browsers
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🎨 Design Credits

- **Icons**: Font Awesome 6.0
- **Typography**: Inter font family by Google Fonts
- **Design System**: Inspired by modern CRM interfaces
- **Color Palette**: Tailwind CSS color system

## 📞 Support

For questions or support, please refer to the project documentation or create an issue in the repository.

---

**Built with ❤️ for modern web applications**
