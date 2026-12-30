# Zoom lens, 7 elements, 21.7 to 61.3 mm, f/5.1 to 7.1

- lens: US6038083A/embodiment-1
- source: US6038083A
- example: Tables 1 and 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.7 to 61.3
- f_number: 5.1 to 7.1
- half_field_deg: 38.1 to 15.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Compact zoom lens". It has 7 elements
and 5 aspheric surfaces. The focal length is 21.7 to 61.3 mm at f/5.1 to 7.1, with a half field of
38.1 to 15.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 |
|---|---|---|---|---|---|---|
| 1 | 21.7 | 5.1 | 38.1 | 3.43 | 7.38 | 3.654697 |
| 2 | 61.3 | 7.1 | 15.7 | 2.75 | 0.07 | 39.95035 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.311 | 1.47 | 1.84665 / 23.9 | element 1 |
| 2 | -18.369 | 0.1 | air |  |
| 3 | 21.037 | 2.37 | 1.51824 / 59 | element 2, asphere |
| 4 | 100.544 | d4 | air | asphere |
| 5 | -45.95 | 1.79 | 1.48749 / 70.4 | element 3 |
| 6 | -26.574 | 0.1 | air |  |
| 7 | 29.204 | 2.59 | 1.49577 / 81.6 | element 4 |
| 8 | -15.882 | d8 | air | asphere |
| 9 | -14.627 | 1.45 | 1.49023 / 57.5 | element 5, asphere |
| 10 | -22.485 | 0.1 | air | asphere |
| 11 | -193.684 | 1.6 | 1.80518 / 25.5 | element 6 |
| 12 | -42.751 | 3.8 | air |  |
| 13 | -8.379 | 1.07 | 1.66704 / 44 | element 7 |
| 14 | -66.348 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.29568 | -1.53406E-04 | -1.26331E-08 | 1.08191E-08 | -1.09177E-09 |
| 4 | 0.39885 | -1.00998E-04 | 2.41393E-06 | -4.69687E-08 | 4.59592E-10 |
| 8 | 3.77048 | 1.58714E-04 | 3.13457E-06 | -3.78335E-08 | 3.72225E-10 |
| 9 | 2.45235 | 6.46386E-04 | -4.30159E-07 | -3.12001E-08 | 1.20938E-09 |
| 10 | 7.23019 | 4.70639E-04 | -1.81706E-06 | -3.65633E-08 | 9.82233E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.7 | mm | 0.0868 | printed | Tables 1 and 2 in text.md |
| f_2 | focal length | position 2 | 61.3 | mm | 0.245 | printed | Tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 7 is printed as -29.204. It is taken as +29.204: only so do the printed focal lengths
  follow, and the other two embodiments print plus there.
- The patent says that the diaphragm lies between the first and the second lens group (surfaces 4
  and 5). It does not print the place.
- The patent's formula has 1 - k in place of 1 + K, so K here is k - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
