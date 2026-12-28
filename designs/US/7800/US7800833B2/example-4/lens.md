# Zoom lens, 9 elements, 5.11 to 48.99 mm, f/3.24 to 6

- lens: US7800833B2/example-4
- source: US7800833B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.11 to 48.99
- f_number: 3.24 to 6
- half_field_deg: 40.23 to 4.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Electronic imaging apparatus". It has 9
elements and 8 aspheric surfaces. The focal length is 5.11 to 48.99 mm at f/3.24 to 6, with a half
field of 40.23 to 4.51 degrees. The table gives 3 positions.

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
| 1 | 5.11 | 3.24 | 40.225 | 0.18 | 16.03 | 2.96 | 3.93 |
| 2 | 15.78 | 4.95 | 13.495 | 8.37 | 8.55 | 11.63 | 3.73 |
| 3 | 48.99 | 6 | 4.51 | 16.2 | 1.74 | 16.63 | 3.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.015 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 16.318 | 3.62 | 1.59201 / 67.02 | element 2 |
| 3 | -95.128 | d3 | air | asphere |
| 4 | -72.309 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 7.089 | 2.58 | air | asphere |
| 6 | -222.779 | 1.64 | 2.10225 / 16.79 | element 4 |
| 7 | -18.442 | 0.8 | 1.83481 / 42.71 | element 5 |
| 8 | 56.401 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 5.596 | 2.49 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -19.119 | 0.08 | air | asphere |
| 12 | 5.586 | 1.46 | 1.497 / 81.54 | element 7 |
| 13 | 38.7 | 0.71 | 2.0033 / 28.27 | element 8 |
| 14 | 3.565 | d14 | air |  |
| 15 | 33.33 | 3 | 1.7433 / 49.33 | element 9, asphere |
| 16 | -14.041 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.25893E-05 | 5.29224E-09 | -2.09551E-10 | 7.93834E-13 |
| 4 | 7.869 | 6.69751E-05 | -2.58449E-06 | 6.22145E-08 | -5.23773E-10 |
| 5 | 0.227 | 1.07973E-04 | 6.32093E-06 | -5.41685E-07 | 1.70854E-08 |
| 8 | -1.493 | -3.10021E-04 | 5.60758E-07 | -8.83358E-08 | -2.21573E-09 |
| 10 | 0.822 | -1.11343E-03 | -3.05892E-05 | -1.85139E-06 | -1.78845E-08 |
| 11 | -2.814 | 4.08676E-04 | -1.21638E-06 | -7.04762E-07 | 1.50032E-07 |
| 15 | 0 | 4.74683E-05 | -7.77189E-07 | 0 | 0 |
| 16 | 0 | 1.67236E-04 | -5.05549E-06 | 6.48089E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11 | mm | 0.0204 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.43 | mm | 0.0217 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.225 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 15.78 | mm | 0.0631 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.17 | mm | 0.0207 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 48.99 | mm | 0.196 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.72 | mm | 0.0245 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 5.10989): printed BF 5.17 is about the table spaces; the
  paraxial focus of the rounded data is 5.11.
- **Doubtful value** `bf_3` (calculated 4.64718): printed BF 4.72 is about the table spaces; the
  paraxial focus of the rounded data is 4.647.
