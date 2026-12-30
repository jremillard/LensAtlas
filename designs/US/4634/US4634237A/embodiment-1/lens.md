# Zoom lens, 20 elements, 9.26 to 134 mm, f/1.6 to 2.2

- lens: US4634237A/embodiment-1
- source: US4634237A
- example: First embodiment in text.md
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
| 1 | 9.26 | 1.6 | 0.7 | 42.4 | 7.2 | 39.65208 |
| 2 | 35 | not given | 29.2 | 10.2 | 10.8 | 39.69738 |
| 3 | 134 | 2.2 | 42.5 | 3.1 | 4.6 | 39.85233 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -536.35 | 2.4 | 1.7847 / 26.07 | element 1 |
| 2 | 104.92 | 6.9 | air |  |
| 3 | 179.11 | 9.4 | 1.59319 / 67.87 | element 2 |
| 4 | -141.55 | 0.2 | air |  |
| 5 | 76.4 | 9.5 | 1.59319 / 67.87 | element 3 |
| 6 | -733.73 | 0.2 | air |  |
| 7 | 53.6 | 6.9 | 1.59319 / 67.87 | element 4 |
| 8 | 123.34 | d8 | air |  |
| 9 | 43.5 | 1 | 1.87739 / 38.13 | element 5 |
| 10 | 17.1 | 3.3 | air |  |
| 11 | 84.82 | 0.9 | 1.84042 / 43.3 | element 6 |
| 12 | 20.74 | 2.2 | 1.80518 / 25.36 | element 7 |
| 13 | 40.08 | 3.4 | air |  |
| 14 | -17.81 | 0.9 | 1.84042 / 43.3 | element 8 |
| 15 | 22.7 | 3.8 | 1.86074 / 23 | element 9 |
| 16 | -48.56 | d16 | air |  |
| 17 | -24.82 | 0.9 | 1.77279 / 49.44 | element 10 |
| 18 | 30.77 | 3.6 | 1.86074 / 23 | element 11 |
| 19 | 382.09 | d19 | air |  |
| 20 | -91.8 | 5.1 | 1.48749 / 70.24 | element 12 |
| 21 | -26.3 | 0.2 | air |  |
| 22 | 230 | 5.5 | 1.44679 / 91.18 | element 13 |
| 23 | -42.18 | 0.2 | air |  |
| 24 | 43.5 | 7.9 | 1.49782 / 82.28 | element 14 |
| 25 | -47.37 | 0.3 | air |  |
| 26 | -43.37 | 1.5 | 1.84042 / 43.3 | element 15 |
| 27 | -1059.38 | 39.7 | air |  |
| 28 | 103 | 2 | 1.87739 / 38.13 | element 16 |
| 29 | 42.84 | 8.7 | 1.4645 / 65.79 | element 17 |
| 30 | -38.79 | 0.2 | air |  |
| 31 | 296.66 | 2 | 1.87739 / 38.13 | element 18 |
| 32 | 26 | 7 | 1.4645 / 65.79 | element 19 |
| 33 | -101.8 | 0.2 | air |  |
| 34 | 27.45 | 4.6 | 1.51118 / 50.91 | element 20 |
| 35 | 311 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.26 | mm | 0.008 | printed | First embodiment in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.008 | printed | First embodiment in text.md |
| f_3 | focal length | position 3 | 134 | mm | 0.008 | printed | First embodiment in text.md |
| f_g1 | focal length of surfaces 1 to 8 |  | 64.44 | mm | 0.004 | printed | f_1 of the first embodiment in text.md |
| f_g2 | focal length of surfaces 9 to 16 |  | -13.16 | mm | 0.004 | printed | f_2 of the first embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
