---
name: Seu Destino Ideal
colors:
  surface: '#f8f9fa'
  surface-dim: '#d9dadb'
  surface-bright: '#f8f9fa'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f4f5'
  surface-container: '#edeeef'
  surface-container-high: '#e7e8e9'
  surface-container-highest: '#e1e3e4'
  on-surface: '#191c1d'
  on-surface-variant: '#404850'
  inverse-surface: '#2e3132'
  inverse-on-surface: '#f0f1f2'
  outline: '#707881'
  outline-variant: '#bfc7d1'
  surface-tint: '#006399'
  primary: '#005d90'
  on-primary: '#ffffff'
  primary-container: '#0077b6'
  on-primary-container: '#f3f7ff'
  inverse-primary: '#94ccff'
  secondary: '#b72313'
  on-secondary: '#ffffff'
  secondary-container: '#fe563f'
  on-secondary-container: '#5b0200'
  tertiary: '#266449'
  on-tertiary: '#ffffff'
  tertiary-container: '#417d61'
  on-tertiary-container: '#dfffeb'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#cde5ff'
  primary-fixed-dim: '#94ccff'
  on-primary-fixed: '#001d32'
  on-primary-fixed-variant: '#004b74'
  secondary-fixed: '#ffdad4'
  secondary-fixed-dim: '#ffb4a7'
  on-secondary-fixed: '#400100'
  on-secondary-fixed-variant: '#920600'
  tertiary-fixed: '#b1f0ce'
  tertiary-fixed-dim: '#95d4b3'
  on-tertiary-fixed: '#002114'
  on-tertiary-fixed-variant: '#0e5138'
  background: '#f8f9fa'
  on-background: '#191c1d'
  surface-variant: '#e1e3e4'
typography:
  headline-xl:
    fontFamily: Plus Jakarta Sans
    fontSize: 40px
    fontWeight: '800'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 32px
    fontWeight: '700'
    lineHeight: '1.3'
  headline-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 24px
    fontWeight: '700'
    lineHeight: '1.4'
  body-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
  label-bold:
    fontFamily: Plus Jakarta Sans
    fontSize: 14px
    fontWeight: '700'
    lineHeight: '1.2'
  label-sm:
    fontFamily: Plus Jakarta Sans
    fontSize: 12px
    fontWeight: '500'
    lineHeight: '1.2'
  headline-xl-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 32px
    fontWeight: '800'
    lineHeight: '1.2'
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 8px
  container-max-width: 1200px
  gutter: 24px
  sidebar-width: 320px
  card-padding: 24px
  section-gap: 48px
---

## Brand & Style

The brand personality is **Inspirational, Adventurous, and Trustworthy**. It aims to evoke the visceral feeling of "Wanderlust"—the excitement of discovering a new horizon combined with the clarity of a well-planned itinerary. 

This design system utilizes a **Modern-Organic** aesthetic. It blends the clean, functional layouts of modern SaaS with organic elements like soft shadows and rounded corners that mimic the fluidity of nature. The visual language focuses on high-quality imagery and a vibrant color story to transform a data-driven recommendation engine into an emotional travel companion. 

The primary design movement is **Modern Minimalism with Glassmorphic accents**, using whitespace to let destination photography breathe while employing subtle translucent layers for UI overlays to maintain a sense of depth and lightness.

## Colors

The palette is rooted in the natural world. **Oceanic Blue (#0077B6)** serves as the primary brand anchor, representing depth and reliability. **Electric Coral (#FF5740)** is used as a high-energy accent for calls to action, providing a vibrant, modern pop that ensures interactive elements stand out. **Forest Green (#2D6A4F)** provides a secondary grounded tone for success states and nature-themed categories.

- **Primary (Oceanic Blue):** Used for headers, active navigation, and primary branding.
- **Secondary (Electric Coral):** Reserved for the "Buscar Destinos" button and critical highlights to drive engagement.
- **Tertiary (Forest Green):** Used for eco-tourism indicators or budget "savings" highlights.
- **Neutral:** A very light grey-white base to ensure a clean, "airy" feeling that contrasts with colorful imagery.
- **Compatibility Spectrum:** Use a gradient from `ocean-deep` to `high-compatibility` to visualize the 0-100 match score.

## Typography

This design system uses **Plus Jakarta Sans** exclusively. Its soft, modern curves and high legibility make it perfect for an approachable travel application. 

- **Headlines:** Use Bold and ExtraBold weights with slightly tightened letter spacing for a punchy, editorial feel.
- **Body Text:** Use Regular weight with a generous line height (1.6) to ensure long destination descriptions are comfortable to read.
- **Labels:** Use uppercase and bold weights for technical data (like currency, days, or "Best Time to Visit") to create a clear visual distinction from narrative text.

## Layout & Spacing

The layout follows a **Fixed-Fluid Hybrid** model optimized for Streamlit’s vertical flow:

- **Sidebar (Fixed 320px):** Houses all input controls (Interests, Budget, Region). It should be treated as the "Control Center."
- **Main Content Area (Fluid):** Displays the results as a vertical stack of elegant cards.
- **Grid:** When displaying the Top 3 results on desktop, use a 3-column responsive grid that reflows into a single column on mobile.
- **Spacing Rhythm:** Use increments of 8px. Use a generous 48px gap between major sections (e.g., between the search trigger and the results) to reduce visual clutter.

## Elevation & Depth

To create a premium feel, the design system avoids heavy, dark shadows in favor of **Tonal Layers and Ambient Depth**:

1.  **Main Cards:** Use a very subtle, large-radius blur shadow (Color: Primary with 5% opacity) to make destination cards appear as if they are floating slightly above the background.
2.  **Glassmorphism Overlays:** Elements that sit atop images (like the compatibility score or country name) should use a backdrop-blur (12px) with a semi-transparent white fill (`surface-glass`).
3.  **Input States:** Active input fields should utilize a 2px solid border in Primary Blue rather than a shadow to maintain a clean, modern aesthetic.

## Shapes

The design system uses a **Rounded (0.5rem / 8px)** base to strike a balance between professional and friendly.

- **Cards and Containers:** Use `rounded-xl` (1.5rem / 24px) for the main destination cards and image containers to soften the visual impact of high-contrast photography.
- **Buttons and Chips:** Use pill-shaped (full rounding) for interest chips and the "Buscar" button to make them feel tactile and interactive.
- **Form Fields:** Use standard `rounded-lg` (1rem / 16px) for text inputs and sliders.

## Components

### 1. Recommendation Cards (The Core)
Cards are the hero of the application. They must feature:
- **Image Header:** A full-bleed image at the top with `rounded-t-xl`.
- **Floating Badge:** The "Compatibility Score" should be a circular glassmorphic element in the top right corner of the image.
- **Data Grid:** Use a 2x2 grid below the description for "Best Time," "Safety," "Cost," and "Duration" with clear icons.

### 2. Interest Chips
Multi-select interests should appear as rounded pills. 
- **Inactive:** Light grey background with a thin border. 
- **Active:** Primary Blue background with white text and a small "check" icon.

### 3. Primary Button (Action)
The "Buscar Destinos" button should be the only element using the **Electric Coral (#FF5740)**. Use a bold weight and a slight scale-up animation on hover to invite the user to click.

### 4. Compatibility Meter
Instead of a simple number, use a horizontal progress bar with a gradient.
- **Low (0-49):** Neutral grey/blue.
- **Medium (50-79):** Primary Blue.
- **High (80-100):** A vibrant gradient from Primary Blue to High-Compatibility Cyan.

### 5. Streamlit Form Controls
Ensure all Sliders and Select boxes use the Primary Blue as the accent color. Group related filters (Budget, Currency, Days) within a softly tinted container in the sidebar to distinguish them from the interests.