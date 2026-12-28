# Wide-angle lens, 7 elements, 11.4 mm, f/1.8

- lens: US12196926B2/example-1
- source: US12196926B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.4
- f_number: 1.8
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
on-board system, and moving apparatus". It has 7 elements and 6 aspheric surfaces. The focal length
is 11.4 mm at f/1.8, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.97 | 4.8 | 1.536 / 56 | element 1, asphere |
| 2 | 206.08 | 1.18 | air | asphere |
| 3 | 8.59 | 3.55 | 1.583 / 59.4 | element 2, asphere |
| 4 | 3.07 | 6.44 | air | asphere |
| 5 | 19.99 | 5.76 | 1.589 / 61.2 | element 3 |
| 6 | -16.24 | 1.3 | air |  |
| 7 | infinity | 2.5 | air |  |
| 8 | infinity | 2.5 | air | stop |
| 9 | infinity | 0.21 | air |  |
| 10 | 12.14 | 3 | 1.694 / 53.2 | element 4 |
| 11 | -41.94 | 0.2 | air |  |
| 12 | 17.94 | 2.29 | 1.595 / 67.7 | element 5 |
| 13 | -9.27 | 0.81 | 2.001 / 29.1 | element 6 |
| 14 | 23.1 | 0.82 | air |  |
| 15 | 16.53 | 6 | 1.536 / 56 | element 7, asphere |
| 16 | -26.36 | 1.6 | air | asphere |
| 17 | infinity | 1.08 | 1.517 / 64.2 |  |
| 18 | infinity | 0.96 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -4.96 | 1.801E-04 | -1.515E-06 | -3.938E-08 | 4.738E-10 | -1.428E-12 |
| 2 | 0 | 1.289E-03 | -2.155E-05 | 9.639E-08 | -6.271E-10 | 1.269E-11 |
| 3 | 0 | -3.05E-04 | -2.41E-05 | 6.44E-08 | 5.467E-09 | -5.508E-11 |
| 4 | -0.8501 | -3.599E-03 | 1.011E-05 | 1.139E-06 | -3.006E-08 | 2.187E-10 |
| 15 | 1 | -4.403E-04 | 1.099E-05 | -1.188E-06 | 4.888E-08 | -7.735E-10 |
| 16 | 0 | -4.024E-03 | 2.001E-04 | -6.527E-06 | 1.232E-07 | -1.024E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
