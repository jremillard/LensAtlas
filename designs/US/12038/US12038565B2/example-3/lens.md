# Wide-angle lens, 7 elements, 4.05 mm, f/2.8

- lens: US12038565B2/example-3
- source: US12038565B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.05
- f_number: 2.8
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
in-vehicle system, and moving apparatus". It has 7 elements and 4 aspheric surfaces. The focal
length is 4.05 mm at f/2.8, with a half field of 70 degrees.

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
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 670 | 1 | 1.639 / 55.2 | element 1, asphere |
| 2 | 15.16 | 0.71 | air | asphere |
| 3 | 4.18 | 1.46 | 1.851 / 40.1 | element 2, asphere |
| 4 | 5.24 | 1.67 | air |  |
| 5 | -40.74 | 1 | 1.883 / 40.8 | element 3 |
| 6 | 4.57 | 1.73 | air |  |
| 7 | 14.62 | 2 | 1.654 / 39.7 | element 4 |
| 8 | -5.03 | 3.67 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 2223.65 | 1.28 | 1.487 / 70.2 | element 5 |
| 11 | -2.28 | 0.37 | air |  |
| 12 | -2.04 | 0.5 | 1.946 / 18 | element 6 |
| 13 | -4.75 | 1.34 | air |  |
| 14 | 4.46 | 2.63 | 1.583 / 59.5 | element 7, asphere |
| 15 | -4.13 | 0.3 | air |  |
| 16 | infinity | 0.65 | 1.56 / 56 |  |
| 17 | infinity | 1.64 | air |  |
| 18 | infinity | 0.3 | 1.5 / 63 |  |
| 19 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.33E-03 | -1.25E-04 | 2.08E-06 | -1.87E-08 | 1.12E-10 | -4.14E-13 |
| 2 | 9.92365612 | -7.55E-03 | 1.66E-03 | -1.3E-04 | 6.27E-06 | -1.99E-07 | 3.14E-09 |
| 3 | -4.3820869 | -3.68E-03 | 1.08E-03 | -4.38E-05 | -1.77E-06 | 9.82E-08 | 0 |
| 14 | 0 | -5.98E-04 | -1.39E-03 | 2.02E-04 | -1.9E-05 | 7.65E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.05 | mm | 0.0162 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -24.31 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.86 | mm | 0.119 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 70.0 deg | 1.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, stop.
