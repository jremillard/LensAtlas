# Zoom lens, 9 elements, 2.41 to 14.26 mm, f/1.44 to 2.54

- lens: US10908400B2/example-6
- source: US10908400B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.41 to 14.26
- f_number: 1.44 to 2.54
- half_field_deg: 37.8 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, image pickup apparatus including
the same, and control device for the same". It has 9 elements and 2 aspheric surfaces. The focal
length is 2.41 to 14.26 mm at f/1.44 to 2.54, with a half field of 37.8 to 6.2 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.41 | 1.44 | 37.8 | 0.82 | 10.13 | 5.88 | 1.61 |
| 2 | 8.28 | 1.97 | 10.6 | 8.56 | 2.39 | 3.7 | 3.79 |
| 3 | 14.26 | 2.54 | 6.2 | 9.95 | 1 | 1.52 | 5.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.895 | 3.25 | 1.7725 / 49.6 | element 1 |
| 2 | -142.878 | 0.7 | 1.95906 / 17.5 | element 2 |
| 3 | 108.644 | d3 | air |  |
| 4 | 108.363 | 0.4 | 2.001 / 29.1 | element 3 |
| 5 | 4.255 | 2.29 | air |  |
| 6 | -8.593 | 0.35 | 1.91082 / 35.3 | element 4 |
| 7 | 57.441 | 0.38 | air |  |
| 8 | 18.727 | 1.33 | 1.95906 / 17.5 | element 5 |
| 9 | -17.924 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 5.121 | 2.57 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -11.998 | 0.15 | air | asphere |
| 13 | 4.401 | 2.09 | 1.497 / 81.5 | element 7 |
| 14 | 40.127 | 0.35 | 2.001 / 29.1 | element 8 |
| 15 | 3.275 | 0.49 | air |  |
| 16 | 7.743 | 1.31 | 1.497 / 81.5 | element 9 |
| 17 | -9.887 | d17 | air |  |
| 18 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -8.50359E-04 | -2.41097E-06 | -1.36176E-06 | 8.44797E-08 | -3.34219E-09 |
| 12 | 0 | 7.83595E-04 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.41 | mm | 0.00964 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.14 | mm | 0.0166 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.8 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 8.28 | mm | 0.0331 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.32 | mm | 0.0253 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 14.26 | mm | 0.057 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.49 | mm | 0.034 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
