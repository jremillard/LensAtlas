# Zoom lens, 14 elements, 14.036 to 66.672 mm

- lens: US4482218A/example-4
- source: US4482218A
- example: Example 4 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.036 to 66.672
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 14.036 to 66.672 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d5 | d10 | d14 | d28 |
|---|---|---|---|---|---|
| 1 | 14.036 | 1.495 | 19.951 | 7.298 | 15.619 |
| 2 | 29.476 | 13.8309 | 14.5023 | 0.4108 | 15.619 |
| 3 | 66.672 | 20.0881 | 1.3743 | 7.2816 | 15.619 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.146 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 35.583 | 7.87 | 1.58913 / 61 | element 2 |
| 3 | -103.996 | 0.1 | air |  |
| 4 | 27.917 | 4.07 | 1.58913 / 61 | element 3 |
| 5 | 95.165 | d5 | air |  |
| 6 | 363.049 | 0.9 | 1.6935 / 53.2 | element 4 |
| 7 | 12.195 | 2.61 | air |  |
| 8 | -16.671 | 0.9 | 1.6935 / 53.2 | element 5 |
| 9 | 13.785 | 2.79 | 1.80518 / 25.4 | element 6 |
| 10 | -7680.848 | d10 | air |  |
| 11 | 39.088 | 0.9 | 1.64769 / 33.8 | element 7 |
| 12 | 17.07 | 0.54 | air |  |
| 13 | 18.367 | 3.78 | 1.51633 / 64.1 | element 8 |
| 14 | -30.864 | d14 | air |  |
| 15 | infinity | 7.5 | 1.51633 / 64.1 | element 9 |
| 16 | infinity | 2 | air |  |
| 17 | infinity | 1.68 | air | stop |
| 18 | 20.31 | 2.44 | 1.62041 / 60.3 | element 10 |
| 19 | 114.173 | 6 | air |  |
| 20 | infinity | 4.22 | air |  |
| 21 | -127.783 | 4.2 | 1.84666 / 23.9 | element 11 |
| 22 | 16.023 | 6.76 | air |  |
| 23 | 58.319 | 2.41 | 1.60311 / 60.7 | element 12 |
| 24 | -30.084 | 0.5 | air |  |
| 25 | 21.765 | 2.73 | 1.55963 / 61.2 | element 13 |
| 26 | -99.914 | 2 | air |  |
| 27 | infinity | 6 | 1.51633 / 64.1 | element 14 |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.036 | mm | 0.0561 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 15.619 | mm | 0.084216 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 29.476 | mm | 0.118 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 15.619 | mm | 0.176856 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 66.672 | mm | 0.267 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 15.619 | mm | 0.400032 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 20 is a second, fixed diaphragm. The two plates of glass with an index of 1.51633 are the
  prism for the finder and the stripe filter.
- The table was read by an AI from the text of the patent and traced before it was taken.
