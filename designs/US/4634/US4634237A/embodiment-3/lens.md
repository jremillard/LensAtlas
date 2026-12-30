# Zoom lens, 20 elements, 9.26 to 134 mm, f/1.6 to 2.2

- lens: US4634237A/embodiment-3
- source: US4634237A
- example: Third embodiment in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.26 to 134
- f_number: 1.6 to 2.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 20 elements with spherical
surfaces only. The focal length is 9.26 to 134 mm at f/1.6 to 2.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d16 | d19 | d35 |
|---|---|---|---|---|---|---|
| 1 | 9.26 | 1.6 | 0.11 | 42.69 | 7.21 | 39.51835 |
| 2 | 35 | not given | 28.66 | 10.53 | 10.81 | 39.51601 |
| 3 | 134 | 2.2 | 41.94 | 3.43 | 4.62 | 39.5377 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -558.96 | 5.6 | 1.79208 / 24.16 | element 1 |
| 2 | 105.79 | 5.5 | air |  |
| 3 | 189.23 | 9.4 | 1.59522 / 68.03 | element 2 |
| 4 | -144.3 | 0.2 | air |  |
| 5 | 75.76 | 9.5 | 1.59522 / 68.03 | element 3 |
| 6 | -781.31 | 0.2 | air |  |
| 7 | 53.69 | 6.9 | 1.59523 / 68.03 | element 4 |
| 8 | 134.86 | d8 | air |  |
| 9 | 43.11 | 1 | 1.883 / 36.96 | element 5 |
| 10 | 17.27 | 3.3 | air |  |
| 11 | 85.13 | 0.9 | 1.84491 / 42.14 | element 6 |
| 12 | 18.28 | 2.2 | 1.81281 / 23.53 | element 7 |
| 13 | 42.2 | 3.4 | air |  |
| 14 | -18.46 | 0.9 | 1.8449 / 42.16 | element 8 |
| 15 | 23.38 | 3.8 | 1.8705 / 21.22 | element 9 |
| 16 | -56.26 | d16 | air |  |
| 17 | -24.82 | 0.9 | 1.77659 / 48.93 | element 10 |
| 18 | 30.78 | 3.6 | 1.8705 / 21.22 | element 11 |
| 19 | 382.1 | d19 | air |  |
| 20 | -91.8 | 5.1 | 1.48946 / 71.87 | element 12 |
| 21 | -26.3 | 0.2 | air |  |
| 22 | 230 | 5.5 | 1.44821 / 92.22 | element 13 |
| 23 | -42.18 | 0.2 | air |  |
| 24 | 43.5 | 7.9 | 1.50009 / 83.07 | element 14 |
| 25 | -47.38 | 0.3 | air |  |
| 26 | -43.37 | 1.5 | 1.84486 / 42.14 | element 15 |
| 27 | -1059.34 | 39.75 | air |  |
| 28 | 103 | 2 | 1.88297 / 36.94 | element 16 |
| 29 | 42.84 | 8.7 | 1.46593 / 66.85 | element 17 |
| 30 | -38.79 | 0.2 | air |  |
| 31 | 296.66 | 2 | 1.88298 / 36.94 | element 18 |
| 32 | 26 | 7 | 1.46593 / 66.85 | element 19 |
| 33 | -101.8 | 0.2 | air |  |
| 34 | 27.45 | 4.6 | 1.51239 / 50.19 | element 20 |
| 35 | 311 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.26 | mm | 0.008 | printed | Third embodiment in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.008 | printed | Third embodiment in text.md |
| f_3 | focal length | position 3 | 134 | mm | 0.008 | printed | Third embodiment in text.md |
| f_g1 | focal length of surfaces 1 to 8 |  | 64.44 | mm | 0.004 | printed | f_1 of the third embodiment in text.md |
| f_g2 | focal length of surfaces 9 to 16 |  | -13.16 | mm | 0.004 | printed | f_2 of the third embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
