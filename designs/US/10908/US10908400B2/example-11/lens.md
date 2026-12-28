# Zoom lens, 9 elements, 2.32 to 11.2 mm, f/1.44 to 2.39

- lens: US10908400B2/example-11
- source: US10908400B2
- example: Numerical Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.32 to 11.2
- f_number: 1.44 to 2.39
- half_field_deg: 39.7 to 7.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, image pickup apparatus including
the same, and control device for the same". It has 9 elements and 2 aspheric surfaces. The focal
length is 2.32 to 11.2 mm at f/1.44 to 2.39, with a half field of 39.7 to 7.9 degrees. The table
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
| 1 | 2.32 | 1.44 | 39.7 | 0.94 | 9.58 | 5.4 | 1.6 |
| 2 | 6.82 | 1.91 | 12.9 | 7.94 | 2.58 | 3.35 | 3.65 |
| 3 | 11.2 | 2.39 | 7.9 | 9.28 | 1.24 | 1.3 | 5.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.105 | 3.7 | 1.7725 / 49.6 | element 1 |
| 2 | -65.729 | 0.7 | 1.95906 / 17.5 | element 2 |
| 3 | 336.527 | d3 | air |  |
| 4 | -171.93 | 0.4 | 1.95375 / 32.3 | element 3 |
| 5 | 4.408 | 2.19 | air |  |
| 6 | -8.233 | 0.35 | 1.91082 / 35.3 | element 4 |
| 7 | 60.415 | 0.43 | air |  |
| 8 | 21.515 | 1.29 | 1.95906 / 17.5 | element 5 |
| 9 | -17.462 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 4.979 | 3.01 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -12.434 | 0.15 | air | asphere |
| 13 | 4.832 | 1.75 | 1.497 / 81.5 | element 7 |
| 14 | 25.948 | 0.35 | 2.001 / 29.1 | element 8 |
| 15 | 3.451 | 0.65 | air |  |
| 16 | 5.575 | 1.6 | 1.497 / 81.5 | element 9 |
| 17 | -10.43 | d17 | air |  |
| 18 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -9.20439E-04 | -1.83244E-05 | 1.20367E-06 | -1.2865E-07 | 2.418E-09 |
| 12 | 0 | 8.51021E-04 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.32 | mm | 0.00928 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.14 | mm | 0.0166 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.7 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 6.82 | mm | 0.0273 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.19 | mm | 0.0248 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 11.2 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.24 | mm | 0.033 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
