# Zoom lens, 14 elements, 28.83 to 131 mm

- lens: US4659188A/table-2
- source: US4659188A
- example: TABLE II in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.83 to 131
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 28.83 to 131 mm. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d5 | d12 | d17 | d26 |
|---|---|---|---|---|---|
| 1 | 28.83 | 1 | 19.33 | 16.61 | 56.93 |
| 2 | 50.01 | 14.92 | 11.77 | 10.25 | 68.19 |
| 3 | 85.01 | 26.31 | 6.24 | 4.38 | 78.01 |
| 4 | 131 | 34.52 | 1.51 | 0.91 | 83.26 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.69 | 2.5 | 1.805 / 25.5 | element 1 |
| 2 | 56.19 | 10.27 | 1.517 / 64.2 | element 2 |
| 3 | -144.312 | 0.2 | air |  |
| 4 | 40.25 | 4.1 | 1.806 / 40.7 | element 3 |
| 5 | 69.987 | d5 | air |  |
| 6 | 61 | 1.5 | 1.806 / 40.7 | element 4 |
| 7 | 15.18 | 5.18 | air |  |
| 8 | -40 | 1.4 | 1.773 / 49.6 | element 5 |
| 9 | 49.5 | 0.2 | air |  |
| 10 | 28 | 7.2 | 1.673 / 32.2 | element 6 |
| 11 | -15.415 | 1.2 | 1.773 / 49.6 | element 7 |
| 12 | -619 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 63.588 | 3.53 | 1.697 / 48.5 | element 8 |
| 15 | -42.087 | 0.48 | air |  |
| 16 | -30.682 | 1.65 | 1.806 / 40.7 | element 9 |
| 17 | -64.5 | d17 | air |  |
| 18 | 34.42 | 4.63 | 1.581 / 40.9 | element 10 |
| 19 | -156.8 | 0.2 | air |  |
| 20 | 114.94 | 9.39 | 1.517 / 52.2 | element 11 |
| 21 | -31.69 | 1.22 | 1.805 / 25.5 | element 12 |
| 22 | 34.42 | 2.48 | air |  |
| 23 | -88 | 2.4 | 1.806 / 40.7 | element 13 |
| 24 | -38.9 | 0.2 | air |  |
| 25 | 104.5 | 2.86 | 1.806 / 40.7 | element 14 |
| 26 | -140 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.83 | mm | 0.008 | printed | TABLE II in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 56.93 | mm | 0.9 | printed | TABLE II in text.md |
| f_2 | focal length | position 2 | 50.01 | mm | 0.008 | printed | TABLE II in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 68.19 | mm | 0.9 | printed | TABLE II in text.md |
| f_3 | focal length | position 3 | 85.01 | mm | 0.008 | printed | TABLE II in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 78.01 | mm | 0.9 | printed | TABLE II in text.md |
| f_4 | focal length | position 4 | 131 | mm | 0.008 | printed | TABLE II in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 83.26 | mm | 0.9 | printed | TABLE II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with three decimals only.
- The third focal length is printed as "5.01" in the text, with the first digit missing.
- The table was read by an AI from the text of the patent and traced before it was taken.
