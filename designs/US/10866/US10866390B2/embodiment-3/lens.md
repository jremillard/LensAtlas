# Camera lens, 13 elements, 87 mm, f/1.24

- lens: US10866390B2/embodiment-3
- source: US10866390B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87
- f_number: 1.24
- half_field_deg: 13.96
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus having
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 87 mm at f/1.24, with a
half field of 13.96 degrees.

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
- Half field: 13.96 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.907 | 5.8 | 1.6968 / 55.5 | element 1, asphere |
| 2 | 282.514 | 0.5 | air |  |
| 3 | 46.588 | 13.03 | 1.497 / 81.5 | element 2 |
| 4 | 142.77 | 0.5 | air |  |
| 5 | 42 | 14 | 1.497 / 81.5 | element 3 |
| 6 | 592.891 | 0.5 | air |  |
| 7 | 201.583 | 2.5 | 1.66565 / 35.6 | element 4 |
| 8 | 28.485 | 13.54 | air |  |
| 9 | infinity | 9.33 | air | stop |
| 10 | -44.951 | 1.6 | 1.66565 / 35.6 | element 5 |
| 11 | 38.698 | 1 | 1.60401 / 24.2 | element 6 |
| 12 | 50.034 | 8.54 | 1.95375 / 32.3 | element 7 |
| 13 | -55.045 | 1.79 | air |  |
| 14 | -42.891 | 1.6 | 1.6398 / 34.5 | element 8 |
| 15 | 35.224 | 8.16 | 1.804 / 46.6 | element 9 |
| 16 | -112.457 | 1.5 | air | asphere |
| 17 | 111.302 | 9.19 | 1.816 / 46.6 | element 10 |
| 18 | -44.595 | 2 | 1.6727 / 32.1 | element 11 |
| 19 | 117.419 | 4.92 | air |  |
| 20 | -80.743 | 2 | 1.58313 / 59.4 | element 12 |
| 21 | 79.203 | 0.85 | air |  |
| 22 | 63.004 | 6.44 | 1.883 / 40.8 | element 13 |
| 23 | -391.644 | 13.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.09691E-07 | -4.75026E-11 | 1.80169E-14 | -1.39805E-17 | 0 |
| 16 | 0 | 2.05426E-06 | -3.50634E-09 | 2.50733E-11 | -7.38892E-14 | 8.38707E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87 | mm | 0.348 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.5 | mm | 0.054 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.96 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
