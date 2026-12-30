# Camera lens, 7 elements, 100 mm, f/4

- lens: US5548447A/table-vi
- source: US5548447A
- example: Table VI in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Photographic lens system". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 34.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 5.4 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.432 | 9.54 | 1.6968 / 55.6 | element 1 |
| 2 | -461.081 | 0 | air |  |
| 3 | -461.081 | 1.18 | 1.69895 / 30 | element 2 |
| 4 | 41.706 | 2.29 | air |  |
| 5 | -99.692 | 1.24 | 1.54072 / 47.2 | element 3 |
| 6 | 27.255 | 2.07 | air |  |
| 7 | 41.291 | 4.51 | 1.62606 / 39.1 | element 4 |
| 8 | -74.939 | 10.8 | air |  |
| 9 | -58.038 | 3.87 | 1.6228 / 56.9 | element 5 |
| 10 | -31.378 | 2.46 | air |  |
| 11 | -22.676 | 1.96 | 1.58144 / 40.8 | element 6 |
| 12 | 1580.834 | 0 | air |  |
| 13 | 1580.834 | 7.47 | 1.67003 / 47.2 | element 7 |
| 14 | -47.22 | 62.28136 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table VI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm D stands between the front group of four lenses and the rear group of three.
  The place in the space is not printed.
- Table VI prints the radii R_3 and R_11 without their minus sign and R_13 with a minus sign. Claim
  8 prints the same lens with the right signs; the focal length, the printed total length of 109.63
  mm and the printed ratios f/f4 = 2.32, f/f5 = 0.96 and f/f67 = -0.93 prove them.
- The table was read by an AI from the text of the patent and traced before it was taken.
