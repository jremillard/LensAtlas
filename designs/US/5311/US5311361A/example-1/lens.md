# Zoom lens, 11 elements, 36.27 to 68.03 mm, f/4.6 to 5.7

- lens: US5311361A/example-1
- source: US5311361A
- example: Example 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.27 to 68.03
- f_number: 4.6 to 5.7
- half_field_deg: 32.5 to 17
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Small three-unit zoom lens". It has 11
elements with spherical surfaces only. The focal length is 36.27 to 68.03 mm at f/4.6 to 5.7, with a
half field of 32.5 to 17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d22 |
|---|---|---|---|---|---|---|
| 1 | 36.27 | 4.6 | 32.5 | 1.97 | 16.6 | 21.04 |
| 2 | 49.65 | 5.2 | 23.5 | 7.28 | 8.96 | 23.65 |
| 3 | 68.03 | 5.7 | 17 | 13.62 | 1.2 | 24.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.916 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 23.954 | 6.5 | 1.56384 / 60.69 | element 2 |
| 3 | 75.072 | 0.15 | air |  |
| 4 | 23.851 | 3.09 | 1.5725 / 57.76 | element 3 |
| 5 | 39.138 | d5 | air |  |
| 6 | 320.73 | 1.22 | 1.72916 / 54.68 | element 4 |
| 7 | 15.548 | 2.48 | air |  |
| 8 | 35.614 | 1.04 | 1.7725 / 49.66 | element 5 |
| 9 | 17.147 | 1.8 | air |  |
| 10 | 17.181 | 2.99 | 1.72825 / 28.46 | element 6 |
| 11 | 41.151 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 12.391 | 2.73 | 1.51633 / 64.15 | element 7 |
| 14 | 486.828 | 0.21 | air |  |
| 15 | 44.548 | 2.26 | 1.51633 / 64.15 | element 8 |
| 16 | -23.044 | 0.89 | air |  |
| 17 | -16.082 | 1 | 1.7847 / 26.3 | element 9 |
| 18 | -43.818 | 6.15 | air |  |
| 19 | -155.375 | 1.97 | 1.54814 / 45.78 | element 10 |
| 20 | -25.088 | 4.16 | air |  |
| 21 | -8.256 | 1.17 | 1.7725 / 49.66 | element 11 |
| 22 | -16.832 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.27 | mm | 0.145 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 21.04 | mm | 0.21762 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 49.65 | mm | 0.199 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 23.65 | mm | 0.2979 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 68.03 | mm | 0.272 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 24.94 | mm | 0.40818 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 19 is -155.375, the patent text has lost the minus sign.
  Only with it do the printed focal lengths and back focus follow at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
