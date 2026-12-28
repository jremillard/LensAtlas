# Wide-angle lens, 11 elements, 5.74 mm, f/2.91

- lens: US12742945B2/example-2
- source: US12742945B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.74
- f_number: 2.91
- half_field_deg: 96.82
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Stereoscopic optical system and image
pickup apparatus". It has 11 elements and one aspheric surface. The focal length is 5.74 mm at
f/2.91, with a half field of 96.82 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 96.82 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.477 | 1.94 | 1.95375 / 32.3 | element 1 |
| 2 | 13.39 | 10.1 | air |  |
| 3 | 36.545 | 1.05 | 1.83481 / 42.7 | element 2 |
| 4 | 20.546 | 3 | air |  |
| 5 | 61.673 | 1.05 | 1.854 / 40.4 | element 3, asphere |
| 6 | 9.845 | 2.09 | air |  |
| 7 | 11.893 | 3.5 | 1.85478 / 24.8 | element 4 |
| 8 | 14.071 | 6.9 | air |  |
| 9 | infinity | 13.25 | 1.51633 / 64.1 |  |
| 10 | infinity | 1 | air |  |
| 11 | 18.144 | 0.75 | 1.91082 / 35.3 | element 5 |
| 12 | 10.52 | 4.25 | 1.5927 / 35.3 | element 6 |
| 13 | -33.345 | 1 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | infinity | 13 | 1.51633 / 64.1 |  |
| 16 | infinity | 1.72 | air |  |
| 17 | 44.257 | 0.94 | 1.95375 / 32.3 | element 7 |
| 18 | 18.233 | 3.15 | 1.497 / 81.5 | element 8 |
| 19 | -35.627 | 0 | air |  |
| 20 | 14.043 | 6.91 | 1.43875 / 94.7 | element 9 |
| 21 | -17.502 | 0.3 | air |  |
| 22 | -37.189 | 4.08 | 1.497 / 81.5 | element 10 |
| 23 | -10.631 | 0.83 | 2.001 / 29.1 | element 11 |
| 24 | -54.546 | 4.27 | air |  |
| 25 | infinity | 11.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 9.42786E-06 | -1.81797E-07 | 2.6038E-09 | -9.7991E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.74 | mm | 0.023 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 11.46 | mm | 0.0458 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
