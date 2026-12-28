# Wide-angle lens, 11 elements, 5.59 mm, f/4.1

- lens: US12742945B2/example-1
- source: US12742945B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.59
- f_number: 4.1
- half_field_deg: 102.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Stereoscopic optical system and image
pickup apparatus". It has 11 elements and one aspheric surface. The focal length is 5.59 mm at
f/4.1, with a half field of 102.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 102.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.212 | 2 | 1.91082 / 35.3 | element 1 |
| 2 | 12.305 | 9.23 | air |  |
| 3 | 23.956 | 1.09 | 1.854 / 40.4 | element 2 |
| 4 | 12.069 | 3.85 | air | asphere |
| 5 | 32.411 | 1.09 | 1.90043 / 37.4 | element 3 |
| 6 | 9.048 | 4.18 | 1.85478 / 24.8 | element 4 |
| 7 | 14.719 | 7.49 | air |  |
| 8 | infinity | 13 | 1.51633 / 64.1 |  |
| 9 | infinity | 2 | air |  |
| 10 | 14.807 | 0.8 | 2.001 / 29.1 | element 5 |
| 11 | 9.141 | 4 | 1.62004 / 36.3 | element 6 |
| 12 | -32.731 | 1 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | infinity | 13 | 1.51633 / 64.1 |  |
| 15 | infinity | 1.97 | air |  |
| 16 | 50.909 | 0.97 | 2.001 / 29.1 | element 7 |
| 17 | 19.691 | 3.01 | 1.497 / 81.5 | element 8 |
| 18 | -30.051 | 0 | air |  |
| 19 | 12.552 | 6.53 | 1.43875 / 94.7 | element 9 |
| 20 | -16.148 | 0.3 | air |  |
| 21 | -17.94 | 3.21 | 1.59522 / 67.7 | element 10 |
| 22 | -11.478 | 0.86 | 2.001 / 29.1 | element 11 |
| 23 | -80.041 | 2.05 | air |  |
| 24 | infinity | 11.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.0946957 | -2.0028E-05 | 1.39815E-07 | -2.65465E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.59 | mm | 0.0224 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 11.46 | mm | 0.0458 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
