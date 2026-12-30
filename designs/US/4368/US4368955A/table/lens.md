# Zoom lens, 26 elements, 18 to 270 mm

- lens: US4368955A/table
- source: US4368955A
- example: TABLE in text.md
- type: zoom lens
- elements: 26
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 18 to 270
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pierre Angenieux for television cameras, 15 times, 18 to 270 mm. A thick front group
that does not move, two diverging groups that move for zooming, and a fixed rear group with the
prism that splits the colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 26. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d13 | d20 | d25 | d47 |
|---|---|---|---|---|---|
| 1 | 18 | 0.288 | 114.323 | 30 | 24.96569 |
| 2 | 50 | 61.951 | 47.646 | 35.014 | 24.91472 |
| 3 | 120 | 96.069 | 18.8 | 29.742 | 24.92852 |
| 4 | 270 | 113.52 | 24.541 | 6.55 | 25.18332 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.41 | 2.49 | 1.689 / 49.6 | element 1 |
| 2 | 93.16 | 25 | air |  |
| 3 | -137.53 | 2.088 | 1.689 / 49.6 | element 2 |
| 4 | 395.18 | 0.5 | air |  |
| 5 | 163.7 | 7 | 1.8 / 45.6 | element 3 |
| 6 | 247.13 | 26 | air |  |
| 7 | 488.6 | 1.945 | 1.8051 / 25.5 | element 4 |
| 8 | 158.05 | 25 | 1.48725 / 70.4 | element 5 |
| 9 | -139.46 | 0.156 | air |  |
| 10 | 282.29 | 18 | 1.6405 / 60.1 | element 6 |
| 11 | -362.36 | 0.078 | air |  |
| 12 | 140.62 | 11 | 1.6405 / 60.1 | element 7 |
| 13 | 560.32 | d13 | air |  |
| 14 | 94.63 | 2 | 1.8 / 45.6 | element 8 |
| 15 | 54.52 | 11 | air |  |
| 16 | -435.05 | 2 | 1.8 / 45.6 | element 9 |
| 17 | 283.88 | 4 | air |  |
| 18 | -127.56 | 2 | 1.713 / 53.8 | element 10 |
| 19 | 44.22 | 10 | 1.788 / 25.9 | element 11 |
| 20 | 143.8 | d20 | air |  |
| 21 | -77.95 | 2 | 1.744 / 44.8 | element 12 |
| 22 | 270.34 | 7 | air |  |
| 23 | -61.02 | 2 | 1.744 / 44.8 | element 13 |
| 24 | 76.42 | 12 | 1.788 / 25.9 | element 14 |
| 25 | -81.91 | d25 | air |  |
| 26 | 257.07 | 15 | 1.689 / 49.6 | element 15 |
| 27 | -100.76 | 0.5 | air |  |
| 28 | 291.24 | 7 | 1.689 / 49.6 | element 16 |
| 29 | -4276.76 | 0.5 | air |  |
| 30 | 138.27 | 16 | 1.623 / 58.1 | element 17 |
| 31 | -83.36 | 2.32 | 1.7315 / 28.4 | element 18 |
| 32 | 430.87 | 14 | air |  |
| 33 | -98.95 | 10 | 1.6204 / 60.3 | element 19 |
| 34 | -64.86 | 2 | 1.7315 / 28.4 | element 20 |
| 35 | -956.8 | 0.2 | air |  |
| 36 | 97.47 | 10 | 1.6204 / 60.3 | element 21 |
| 37 | -1670.3 | 60 | air |  |
| 38 | -100.92 | 6 | 1.699 / 30.1 | element 22 |
| 39 | -64.28 | 5 | air |  |
| 40 | -80.25 | 2.32 | 1.696 / 36.5 | element 23 |
| 41 | 51.18 | 5.8 | air |  |
| 42 | 80.82 | 10 | 1.6204 / 60.3 | element 24 |
| 43 | -89.41 | 0.232 | air |  |
| 44 | 78.15 | 4.64 | 1.62 / 36.3 | element 25 |
| 45 | 5667.83 | 1.16 | air |  |
| 46 | infinity | 65.2 | 1.5168 / 64.2 | element 26 |
| 47 | infinity | d47 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18 | mm | 0.055 | printed | TABLE in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.055 | printed | TABLE in text.md |
| f_3 | focal length | position 3 | 120 | mm | 0.055 | printed | TABLE in text.md |
| f_4 | focal length | position 4 | 270 | mm | 0.055 | printed | TABLE in text.md |
| f_g1 | focal length of the group | surfaces 1 to 13 | 131.143 | mm | 0.5 | printed | (15) in text.md |
| f_g2 | focal length of the group | surfaces 14 to 20 | -45.384 | mm | 0.5 | printed | (15) in text.md |
| f_g3 | focal length of the group | surfaces 21 to 25 | -79.526 | mm | 0.5 | printed | (15) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space e20 at 270 mm is printed as 29.742, the same number as e25 at 120 mm. Used here: 24.541.
  With it the three spaces add up to 144.611 as at the other three positions. The focal length does
  not decide it (268.04 against 267.87).
- The printed focal lengths are rounded: the table gives 18.96, 50.11, 120.1 and 268.0.
- Surfaces 46 and 47 are the prism that splits the colors.
- The table was read by an AI from the text of the patent and traced before it was taken.
