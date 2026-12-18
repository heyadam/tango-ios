# Tango iOS

[![Install in Tango](https://heyadam.github.io/tango/install/badge.svg)](https://heyadam.github.io/tango/install/#repo=heyadam/tango-ios&branch=main&path=iOS.tangolibrary)

The official iOS design system for [Tango](https://github.com/heyadam/tango). Explore 23 components and 5 editable templates built from ordinary Tango views and patches.

| Button | Toggle | Segmented Control |
|:---:|:---:|:---:|
| ![Button](previews/Button.png) | ![Toggle](previews/Toggle.png) | ![Segmented Control](previews/Segmented%20Control.png) |

[Browse all 28 previews](previews) · [Library files](iOS.tangolibrary) · [Changelog](CHANGELOG.md)

## Use in Tango

Use a Mac build with design system support. Tango includes an offline snapshot. The badge opens the library and checks for updates if already installed. In an open prototype, choose **Component → iOS** to insert a control or **Update Available** to review changes. You choose when to apply each update.

The source is `heyadam/tango-ios`, branch `main`, path `iOS.tangolibrary`. Older Tango builds may need an update before the badge works.

## Make your own library

1. Choose **Use this template → Create a new repository** and clone your copy.
2. From your new checkout, run the command below with Python 3.9 or newer. Replace both arguments with your own details.

   ```sh
   python3 start.py "Market" your-team/market
   ```

3. Open `Market.tangolibrary` in Tango. Edit components in the Views sidebar and save. The script creates fresh library and component IDs, keeps internal connections intact and updates your README badge. Run it only once, before editing.
4. Commit your new package and README to `main`. You can remove the original iOS package and example previews from your copy. Share the new badge with your team.

For a local experiment, choose **Component → Manage Design Systems → iOS → Duplicate Library**. You can commit that copy directly instead of running the script.

## Contribute

Edit the original package in Tango and submit a pull request. Preserve existing component and port IDs so old prototypes can upgrade. Include relevant preview changes. The app ships a snapshot of the package for offline use.

[MIT License](LICENSE)
