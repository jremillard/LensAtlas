# Zoom lens, 13 elements, 14.021 to 66.601 mm

- lens: US4482218A/example-1
- source: US4482218A
- example: Example 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.021 to 66.601
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 14.021 to 66.601 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d5 | d10 | d14 | d26 |
|---|---|---|---|---|---|
| 1 | 14.021 | 1.495 | 19.951 | 16.798 | 15.895 |
| 2 | 29.445 | 13.8309 | 14.5023 | 9.9108 | 15.895 |
| 3 | 66.601 | 20.0881 | 1.3743 | 16.7816 | 15.895 |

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
| 15 | infinity | 1.68 | air | stop |
| 16 | 19.776 | 2.67 | 1.54072 / 47.2 | element 9 |
| 17 | 182.914 | 6 | air |  |
| 18 | infinity | 4.25 | air |  |
| 19 | -112.675 | 4.2 | 1.84666 / 23.9 | element 10 |
| 20 | 15.741 | 6.04 | air |  |
| 21 | 50.297 | 3 | 1.60311 / 60.7 | element 11 |
| 22 | -30.735 | 0.5 | air |  |
| 23 | 22.374 | 3.51 | 1.55963 / 61.2 | element 12 |
| 24 | -77.846 | 2 | air |  |
| 25 | infinity | 6 | 1.51633 / 64.1 | element 13 |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.021 | mm | 0.0561 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 15.895 | mm | 0.084126 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 29.445 | mm | 0.118 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 15.895 | mm | 0.17667 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 66.601 | mm | 0.266 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 15.895 | mm | 0.399606 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 18 is a second, fixed diaphragm. The plate of glass at the end is a stripe filter.
- The table was read by an AI from the text of the patent and traced before it was taken.
