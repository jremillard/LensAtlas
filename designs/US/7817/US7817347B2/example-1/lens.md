# Zoom lens, 9 elements, 5.11 to 47.81 mm, f/3.54 to 6

- lens: US7817347B2/example-1
- source: US7817347B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.11 to 47.81
- f_number: 3.54 to 6
- half_field_deg: 41.04 to 4.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.11 to 47.81 mm at f/3.54
to 6, with a half field of 41.04 to 4.54 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.11 | 3.54 | 41.04 | 0.3 | 12.41 | 4.28 | 6.16 |
| 2 | 14.96 | 5.23 | 14.29 | 8.11 | 5.4 | 13.5 | 6.44 |
| 3 | 47.81 | 6 | 4.54 | 18.43 | 1.14 | 17.72 | 3.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.671 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 16.177 | 3.85 | 1.497 / 81.54 | element 2 |
| 3 | -66.153 | d3 | air | asphere |
| 4 | -24.07 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 5.779 | 2.57 | air | asphere |
| 6 | 59.959 | 1.6 | 2.0017 / 20.64 | element 4 |
| 7 | -12.272 | 0.6 | 1.7725 / 49.6 | element 5 |
| 8 | 54.857 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 4.18 | 2.35 | 1.497 / 81.54 | element 6, asphere |
| 11 | -14.626 | 0.1 | air | asphere |
| 12 | 5.823 | 0.7 | 2.0017 / 20.64 | element 7 |
| 13 | 3.62 | d13 | air | asphere |
| 14 | 62.555 | 1.6 | 1.76802 / 49.24 | element 8 |
| 15 | -20.469 | d15 | air |  |
| 16 | -46.81 | 0.4 | 1.52542 / 55.78 | element 9, asphere |
| 17 | -75.059 | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.04323E-05 | -3.00803E-08 | 0 | 0 |
| 4 | 0 | 1.1805E-03 | -4.90687E-05 | 9.80445E-07 | -8.25305E-09 |
| 5 | 0 | 1.21707E-03 | 3.60823E-05 | -2.55122E-06 | -1.82263E-08 |
| 8 | 0 | -4.99108E-04 | -1.60668E-05 | 4.60705E-07 | -4.90352E-09 |
| 10 | 0 | -1.33737E-03 | -2.81594E-05 | -3.78589E-06 | -7.30724E-08 |
| 11 | 0 | 9.13071E-04 | -6.3811E-05 | 2.56974E-06 | -2.74414E-08 |
| 13 | 0 | -2.41554E-05 | 8.05573E-05 | 0 | 0 |
| 16 | -0.082 | 3.20633E-05 | 3.75035E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11 | mm | 0.0204 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.19 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.04 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 14.96 | mm | 0.0598 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.16 | mm | 0.00748 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 47.81 | mm | 0.191 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.28 | mm | 0.0239 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 1.1409): printed BF 1.16; paraxial focus of the rounded data
  is 1.141.
