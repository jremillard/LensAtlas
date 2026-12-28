# Zoom lens, 9 elements, 5.14 to 49.07 mm, f/3.22 to 6

- lens: US7800833B2/example-3
- source: US7800833B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 49.07
- f_number: 3.22 to 6
- half_field_deg: 40.2 to 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Electronic imaging apparatus". It has 9
elements and 8 aspheric surfaces. The focal length is 5.14 to 49.07 mm at f/3.22 to 6, with a half
field of 40.2 to 4.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.14 | 3.22 | 40.2 | 0.18 | 16.03 | 2.97 | 3.93 |
| 2 | 15.85 | 4.92 | 13.43 | 8.37 | 8.55 | 11.62 | 3.71 |
| 3 | 49.07 | 6 | 4.5 | 16.2 | 1.75 | 16.62 | 3.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.909 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 16.72 | 3.62 | 1.61881 / 63.85 | element 2 |
| 3 | -99.283 | d3 | air | asphere |
| 4 | -76.528 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 7.133 | 2.58 | air | asphere |
| 6 | -206.923 | 1.63 | 2.10225 / 16.79 | element 4 |
| 7 | -18.64 | 0.8 | 1.83481 / 42.71 | element 5 |
| 8 | 54.142 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 5.593 | 2.49 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -19.473 | 0.08 | air | asphere |
| 12 | 5.572 | 1.46 | 1.497 / 81.54 | element 7 |
| 13 | 37.089 | 0.71 | 2.0033 / 28.27 | element 8 |
| 14 | 3.573 | d14 | air |  |
| 15 | 32.825 | 3 | 1.7433 / 49.33 | element 9, asphere |
| 16 | -14.479 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.14689E-05 | 4.83606E-09 | -2.02752E-10 | 7.85884E-13 |
| 4 | 9.178 | 8.86386E-05 | -2.97753E-06 | 4.62415E-08 | -3.04205E-10 |
| 5 | 0.265 | 1.50448E-04 | 6.43712E-06 | -2.33528E-07 | -2.6616E-09 |
| 8 | -1.493 | -3.07535E-04 | -4.47187E-06 | 2.37774E-07 | -5.43727E-09 |
| 10 | 0.822 | -1.07173E-03 | -3.12892E-05 | -1.48549E-06 | -1.40758E-08 |
| 11 | -3.282 | 4.48842E-04 | 3.09551E-06 | -8.51889E-07 | 1.92356E-07 |
| 15 | 0 | 3.25911E-05 | 1.49778E-07 | 0 | 0 |
| 16 | 0 | 1.36486E-04 | -4.26236E-06 | 7.39509E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.44 | mm | 0.0218 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.2 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 15.85 | mm | 0.0634 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.15 | mm | 0.0206 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 49.07 | mm | 0.196 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.75 | mm | 0.0245 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_1` (calculated 5.4127): printed BF 5.44 is about the table spaces; the
  paraxial focus of the rounded data is 5.413.
- **Doubtful value** `bf_2` (calculated 5.0979): printed BF 5.15 is about the table spaces; the
  paraxial focus of the rounded data is 5.098.
- **Doubtful value** `bf_3` (calculated 4.66253): printed BF 4.75 is about the table spaces; the
  paraxial focus of the rounded data is 4.663.
