# Zoom lens, 7 elements, 5.91 to 17.1 mm, f/2.84 to 5.01

- lens: US6710934B2/embodiment-1
- source: US6710934B2
- example: First embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.91 to 17.1
- f_number: 2.84 to 5.01
- half_field_deg: 30.335 to 10.845
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and 4 aspheric surfaces. The focal length is 5.91 to 17.1 mm at f/2.84 to 5.01, with a half
field of 30.335 to 10.845 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.91 | 2.84 | 30.335 | 14.504 | 5.275 | 2.589 | 1.708441 |
| 2 | 11.53 | 3.88 | 15.965 | 5.277 | 11.341 | 3.081 | 1.704107 |
| 3 | 17.1 | 5.01 | 10.845 | 2.45 | 18.365 | 2.611 | 1.694106 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.862 | 1.5 | 1.806 / 40.7 | element 1 |
| 2 | 4.805 | 1.46 | air | asphere |
| 3 | 8.013 | 2.15 | 1.847 / 23.8 | element 2 |
| 4 | 21.56 | d4 | air |  |
| 5 | infinity | 0.65 | air | stop |
| 6 | 8.409 | 2.72 | 1.515 / 63.1 | element 3, asphere |
| 7 | -10.781 | 0.18 | air | asphere |
| 8 | 13.183 | 1.88 | 1.804 / 46.5 | element 4 |
| 9 | -5.427 | 0.6 | 1.648 / 33.8 | element 5 |
| 10 | 4.705 | d10 | air |  |
| 11 | 83.143 | 1.66 | 1.515 / 63.1 | element 6 |
| 12 | -14.852 | d12 | air | asphere |
| 13 | infinity | 2.35 | 1.517 / 64.2 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.623771 | -3.31139E-05 | 4.79755E-06 | -2.1907E-07 | 1.09278E-09 |
| 6 | -3.87469 | -2.81393E-04 | -3.64877E-05 | -1.17607E-06 | 3.06879E-08 |
| 7 | 0.030886 | 1.57658E-06 | -1.1092E-05 | -1.79964E-06 | 1.20179E-07 |
| 12 | -23.847538 | -6.38389E-04 | 2.49517E-05 | -3.34747E-07 | -1.01431E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.91 | mm | 0.0236 | printed | First embodiment in text.md |
| f_2 | focal length | position 2 | 11.53 | mm | 0.0461 | printed | First embodiment in text.md |
| f_3 | focal length | position 3 | 17.1 | mm | 0.0684 | printed | First embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
