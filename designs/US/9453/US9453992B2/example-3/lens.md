# Zoom lens, 16 elements, 3.71 to 315 mm, f/3.3 to 8

- lens: US9453992B2/example-3
- source: US9453992B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 315
- f_number: 3.3 to 8
- half_field_deg: 40.61 to 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 16 elements and 2 aspheric surfaces. The focal length is 3.71 to 315 mm at f/3.3 to 8,
with a half field of 40.61 to 0.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d23 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.71 | 3.3 | 40.61 | 0.75 | 36.9 | 11.58 | 3 | 4.41 | 8.99 |
| 2 | 19.6 | 4.99 | 11.19 | 41.97 | 3.95 | 10.25 | 6.36 | 12.27 | 17.78 |
| 3 | 315 | 8 | 0.7 | 103.24 | 1 | 0.29 | 10.86 | 38.08 | 17.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.261 | 1.45 | 1.883 / 40.8 | element 1 |
| 2 | 70.266 | 4.45 | 1.43875 / 94.9 | element 2 |
| 3 | 323.503 | 0.05 | air |  |
| 4 | 85 | 3.3 | 1.43875 / 94.9 | element 3 |
| 5 | 451.917 | 0.05 | air |  |
| 6 | 77.578 | 3.25 | 1.43875 / 94.9 | element 4 |
| 7 | 322.152 | d7 | air |  |
| 8 | 33.039 | 0.75 | 1.883 / 40.8 | element 5 |
| 9 | 7.648 | 4.96 | air |  |
| 10 | 104.62 | 0.6 | 1.804 / 46.6 | element 6 |
| 11 | 24.478 | 1.66 | air |  |
| 12 | -32.563 | 0.6 | 1.91082 / 35.3 | element 7 |
| 13 | 39.969 | 0.1 | air |  |
| 14 | 20.348 | 1.95 | 1.95906 / 17.5 | element 8 |
| 15 | -219.764 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 11.694 | 2.9 | 1.55332 / 71.7 | element 9, asphere |
| 18 | 99.313 | 1.02 | air | asphere |
| 19 | 14.578 | 0.6 | 1.804 / 46.6 | element 10 |
| 20 | 11.235 | 0.53 | air |  |
| 21 | 16.8 | 0.6 | 2.0033 / 28.3 | element 11 |
| 22 | 10.614 | 3.45 | 1.497 / 81.5 | element 12 |
| 23 | -15.621 | d23 | air |  |
| 24 | 779.306 | 0.5 | 1.7859 / 44.2 | element 13 |
| 25 | 11 | 1.25 | 1.69895 / 30.1 | element 14 |
| 26 | 21.325 | d26 | air |  |
| 27 | 26.198 | 3.5 | 1.51823 / 58.9 | element 15 |
| 28 | -16.763 | 0.5 | 2.00069 / 25.5 | element 16 |
| 29 | -25.878 | d29 | air |  |
| 30 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 31 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 17 | -2.39707 | 1.46877E-04 | -1.24058E-06 |
| 18 | 0 | 9.15367E-05 | -1.07874E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.01 | mm | 0.04 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 19.6 | mm | 0.0784 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 18.8 | mm | 0.0752 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 315 | mm | 1.26 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 18.31 | mm | 0.158 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
