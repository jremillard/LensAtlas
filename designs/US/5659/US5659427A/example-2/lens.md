# Camera finder eyepiece with adjustable focus, 4 elements, 66.34 mm

- lens: US5659427A/example-2
- source: US5659427A
- example: Example 2 in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a single-lens reflex camera by Olympus Optical Co., Ltd.: a condenser, a pentaprism
(drawn straight) and three lenses that move to fit the eye of the user.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.67 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d4 | d8 |
|---|---|---|
| 1 | 3.639 | 0.307 |
| 2 | 2.873 | 1.073 |
| 3 | 0.615 | 3.331 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140 | 79.611 | 1.51633 / 64.15 | element 1 |
| 2 | infinity | 1.5 | air |  |
| 3 | -112.6511 | 1.275 | 1.72825 / 28.46 | element 2 |
| 4 | 38.3329 | d4 | air |  |
| 5 | 64.3068 | 2.774 | 1.617 / 62.79 | element 3 |
| 6 | -238.3142 | 0.345 | air |  |
| 7 | 34.9388 | 2.314 | 1.7725 / 49.66 | element 4 |
| 8 | -293.4015 | d8 | air |  |
| 9 | infinity | 0.848 | 1.51633 / 64.15 | plate or prism, drawn straight |
| 10 | infinity | 18 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| diopters_1 | vergence of the light at the eye for an object on the focusing screen | position 1 | 1 | 1/m | 0.05 | printed | text.md |
| diopters_2 | vergence of the light at the eye for an object on the focusing screen | position 2 | 0 | 1/m | 0.05 | printed | text.md |
| diopters_3 | vergence of the light at the eye for an object on the focusing screen | position 3 | -3 | 1/m | 0.05 | printed | text.md |
| f_2 | focal length | position 2 | 66.34 | mm | 0.03 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the eye to the focusing screen. Here the light runs the natural
  way, from the screen to the eye: the order is reversed and the signs of the radii are changed.
- Calculated for an object on the focusing screen: the light reaches the eye with +1.00, -0.00,
  -3.00 diopters. The patent prints +1, +0, -3.
- The first distance is that from the focusing screen to surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
