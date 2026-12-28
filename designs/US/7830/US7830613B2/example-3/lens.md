# Zoom lens, 8 elements, 5.06 to 34.24 mm, f/3.17 to 6.11

- lens: US7830613B2/example-3
- source: US7830613B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 34.24
- f_number: 3.17 to 6.11
- half_field_deg: 40.55 to 6.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and an imaging apparatus
incorporating the same". It has 8 elements and 6 aspheric surfaces. The focal length is 5.06 to
34.24 mm at f/3.17 to 6.11, with a half field of 40.55 to 6.29 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.17 | 40.555 | 0.25 | 10.8 | 5.56 | 2 |
| 2 | 12.86 | 4.03 | 16.5 | 6.12 | 3.76 | 5.93 | 5.63 |
| 3 | 34.24 | 6.11 | 6.295 | 11 | 0.6 | 17.16 | 4.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.18 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 11.93 | 3.17 | 1.804 / 46.57 | element 2 |
| 3 | 134.442 | d3 | air |  |
| 4 | 71.138 | 0.8 | 1.883 / 40.76 | element 3 |
| 5 | 4.506 | 2.35 | air |  |
| 6 | -40.694 | 0.5 | 1.7432 / 49.34 | element 4, asphere |
| 7 | 14.333 | 0.1 | air | asphere |
| 8 | 11.089 | 1.31 | 1.92286 / 18.9 | element 5 |
| 9 | 143.834 | d9 | air |  |
| 10 | infinity | -0.3 | air | stop |
| 11 | 3.95 | 1.87 | 1.497 / 81.61 | element 6, asphere |
| 12 | -14.607 | 0.1 | air | asphere |
| 13 | 6.677 | 1.5 | 2.10225 / 16.8 | element 7 |
| 14 | 3.941 | d14 | air | asphere |
| 15 | 10 | 1.64 | 1.52542 / 55.78 | element 8, asphere |
| 16 | 98.516 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 93.493 | -1.62861E-03 | 1.21652E-04 | -3.51498E-06 | 0 |
| 7 | 0 | -2.01098E-03 | 1.23307E-04 | -4.96995E-06 | 1.81378E-08 |
| 11 | -0.84 | 5.07059E-04 | -2.84461E-05 | 0 | 0 |
| 12 | 0 | 7.51952E-06 | -2.4897E-05 | 0 | 0 |
| 14 | -0.756 | 3.57507E-03 | 1.87747E-04 | 4.40623E-05 | 0 |
| 15 | 0 | -3.33826E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.65 | mm | 0.0146 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.555 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 12.86 | mm | 0.0514 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.28 | mm | 0.0291 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 34.24 | mm | 0.137 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.94 | mm | 0.0238 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 5.98872): printed BF 5.94 equals the table spaces; paraxial
  focus of the rounded data is 5.989.
