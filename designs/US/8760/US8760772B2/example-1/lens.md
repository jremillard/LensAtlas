# Projection zoom lens, 15 elements, None mm

- lens: US8760772B2/example-1
- source: US8760772B2
- example: Example 1, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: None
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Delta Electronics from the patent "Projection zoom lens". It has 15
elements with spherical surfaces only. The focal length is None mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d11 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | not given | not given | not given | 7.971 | 43.37 | 2.94 | 25.48 | 2 |
| 2 | not given | not given | not given | 6.356 | 28.71 | 18.34 | 10.36 | 18 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.542 | 2.45 | 1.805181 / 25.425363 |  |
| 2 | 37.848 | 6.8 | air |  |
| 3 | 59.68 | 7.5 | 1.834 / 37.160487 |  |
| 4 | -487.505 | 0.2 | air |  |
| 5 | 56.1 | 1.5 | 1.622992 / 58.165763 |  |
| 6 | 24.628 | 9.33 | air |  |
| 7 | -61.838 | 1.5 | 1.658441 / 50.877554 |  |
| 8 | 61.838 | d8 | air |  |
| 9 | -127.78 | 2.5 | 1.717362 / 29.518091 |  |
| 10 | 35.165 | 10.35 | 1.834 / 37.160487 |  |
| 11 | -60.706 | d11 | air |  |
| 12 | 147.9 | 4.4 | 1.72342 / 37.955602 |  |
| 13 | -90 | d13 | air |  |
| 14 | -72.086 | 1.5 | 1.772499 / 49.598371 |  |
| 15 | 45.276 | 9.52 | air |  |
| 16 | 78.554 | 4.85 | 1.784723 / 25.683446 |  |
| 17 | -78.554 | d17 | air |  |
| 18 | -147.9 | 2.1 | 1.784723 / 25.683446 |  |
| 19 | 77.554 | 1.55 | air |  |
| 20 | 68.73 | 7.15 | 1.496999 / 81.545888 |  |
| 21 | -51.729 | d21 | air |  |
| 22 | -134.263 | 1.7 | 1.834 / 37.160487 |  |
| 23 | 47.424 | 7.35 | 1.496999 / 81.545888 |  |
| 24 | -106.29 | 0.15 | air |  |
| 25 | 116.334 | 5.6 | 1.496999 / 81.545888 |  |
| 26 | -98.288 | 1.97 | air |  |
| 27 | 98.288 | 5.6 | 1.496999 / 81.545888 |  |
| 28 | -116.334 | 10.71 | air |  |
| 29 | infinity | 70 | 1.51633 / 64.142022 | plane plate |
| 30 | infinity | 3.52 | air |  |
| 31 | infinity | 3 | 1.48749 / 70.236252 | plane plate |
| 32 | infinity | 0.48 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance of the paraxial image behind the last surface | position 1, object at infinity | 0.48 | mm | 0.35 | printed | Table 1, last distance |
| image_2 | distance of the paraxial image behind the last surface | position 2, object at infinity | 0.48 | mm | 0.35 | printed | Table 1, last distance |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- Image distance: the patent prints a distance for the display and not for the screen. The screen is at
  a finite distance, so the image of an object at infinity lies a little in front of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
