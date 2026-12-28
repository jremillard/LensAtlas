# Zoom lens, 9 elements, 5.12 to 49.08 mm, f/3.26 to 6

- lens: US7800833B2/example-7
- source: US7800833B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 49.08
- f_number: 3.26 to 6
- half_field_deg: 40.23 to 4.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Electronic imaging apparatus". It has 9
elements and 8 aspheric surfaces. The focal length is 5.12 to 49.08 mm at f/3.26 to 6, with a half
field of 40.23 to 4.53 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 3.26 | 40.23 | 0.18 | 16.03 | 2.98 | 4 |
| 2 | 15.83 | 4.97 | 13.535 | 8.28 | 8.34 | 11.72 | 3.73 |
| 3 | 49.08 | 6 | 4.53 | 16.32 | 1.61 | 16.76 | 3.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.302 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 15.365 | 3.62 | 1.58913 / 61.14 | element 2 |
| 3 | -104.689 | d3 | air | asphere |
| 4 | -93.884 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 6.716 | 2.58 | air | asphere |
| 6 | -700.605 | 1.68 | 2.10225 / 16.79 | element 4 |
| 7 | -19.733 | 0.1 | air |  |
| 8 | -17.664 | 0.8 | 1.83481 / 42.71 | element 5 |
| 9 | 95.016 | d9 | air | asphere |
| 10 | infinity | 0.3 | air | stop |
| 11 | 5.42 | 2.49 | 1.6935 / 53.21 | element 6, asphere |
| 12 | -19.583 | 0.08 | air | asphere |
| 13 | 5.498 | 1.46 | 1.497 / 81.54 | element 7 |
| 14 | 34.975 | 0.54 | 2.0033 / 28.27 | element 8 |
| 15 | 3.525 | d15 | air |  |
| 16 | 39.743 | 3 | 1.7433 / 49.33 | element 9, asphere |
| 17 | -13.961 | d17 | air | asphere |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.23054E-05 | 2.60212E-09 | -3.07823E-10 | 1.71458E-12 |
| 4 | 7.869 | 3.85724E-05 | -1.69314E-06 | 4.09224E-08 | -3.42105E-10 |
| 5 | 0.227 | 4.89518E-05 | 5.35203E-06 | -5.51299E-07 | 1.60553E-08 |
| 9 | -1.493 | -3.26017E-04 | 9.90185E-07 | -1.35284E-07 | -1.79042E-09 |
| 11 | 0.781 | -1.18366E-03 | -2.67284E-05 | -2.83249E-06 | 2.20918E-08 |
| 12 | -2.672 | 4.44282E-04 | 1.65015E-05 | -3.53535E-06 | 3.82848E-07 |
| 16 | 0 | 5.39933E-05 | -2.94851E-06 | 0 | 0 |
| 17 | 0 | 1.52333E-04 | -7.37192E-06 | 8.02981E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.49 | mm | 0.022 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.23 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 15.83 | mm | 0.0633 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.17 | mm | 0.0207 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 49.08 | mm | 0.196 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.74 | mm | 0.0245 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 5.09164): printed BF 5.17 is about the table spaces; the
  paraxial focus of the rounded data is 5.092.
- **Doubtful value** `bf_3` (calculated 4.62719): printed BF 4.74 is about the table spaces; the
  paraxial focus of the rounded data is 4.627.
