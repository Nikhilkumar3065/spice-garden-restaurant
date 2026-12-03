# Spice Garden Restaurant

Spice Garden Restaurant is a fictional Indian restaurant website developed as a sample client website for the ChangeDesk AI project.

## Technology Stack

- HTML5
- CSS3
- JavaScript
- Python and Pillow for image generation only
- GitHub Pages (planned hosting)

## Website Pages

| Page | File | Description |
|---|---|---|
| Home | index.html | Restaurant overview and signature dishes |
| About | about.html | Restaurant story and values |
| Menu | menu.html | Food menu and sample prices |
| Gallery | gallery.html | Food and restaurant illustrations |
| Contact | contact.html | Contact information and demo reservation form |

## Features

- Responsive website design
- Mobile navigation menu
- Food menu and pricing cards
- Restaurant gallery
- Demo table reservation form
- Client-side validation
- Locally stored images

## Intentional Defects

This website contains five intentional defects for testing ChangeDesk AI.

| Issue | File | Description |
|---|---|---|
| Broken link | gallery.html | Explore Our Full Menu points to nonexistent food-menu.html |
| Missing alt attribute | gallery.html | Biryani image has no alt attribute |
| Missing page title | about.html | HTML title element is missing |
| Oversized image | assets/images/hero.jpg | Intentionally generated above 2 MB |
| Outdated phone number | contact.html | Old sample number: +91 00000 22222 |

These defects should not be corrected manually before ChangeDesk AI testing.

## Project Structure

```text
spice-garden-restaurant/
├── index.html
├── about.html
├── menu.html
├── gallery.html
├── contact.html
├── generate_images.py
├── README.md
└── assets/
    ├── css/
    │   └── style.css
    ├── js/
    │   └── script.js
    └── images/
        ├── hero.jpg
        ├── biryani.jpg
        ├── paneer.jpg
        ├── dosa.jpg
        └── interior.jpg
```

## Generate Images

```bash
python -m pip install pillow
python generate_images.py
```

All images are original programmatically generated illustrations.

## Run Locally

Open index.html using the VS Code Live Server extension.

## Deployment

GitHub Pages deployment is planned using the main branch and root directory.

## Purpose

This sample website is used to demonstrate:

- AI-powered website modifications
- Automated website health checks
- GitHub branch and pull request creation
- Before-and-after screenshots
- Human review and approval
- Website deployment
- Change rollback

## Disclaimer

Spice Garden is a fictional demonstration restaurant. All business information, prices and contact details are fictional sample content. The website does not process real payments, food orders or reservations.