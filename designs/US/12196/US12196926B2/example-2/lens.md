# Wide-angle lens, 7 elements, 10.6 mm, f/1.8

- lens: US12196926B2/example-2
- source: US12196926B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.6
- f_number: 1.8
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
on-board system, and moving apparatus". It has 7 elements and 4 aspheric surfaces. The focal length
is 10.6 mm at f/1.8, with a half field of 60 degrees.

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
| 1 | 11.07 | 4.8 | 1.536 / 56 | element 1, asphere |
| 2 | 7.12 | 3.43 | air | asphere |
| 3 | -40.84 | 1.5 | 1.583 / 59.4 | element 2 |
| 4 | 11.76 | 5.45 | air |  |
| 5 | 24.16 | 2.8 | 1.589 / 61.2 | element 3 |
| 6 | -13.78 | 2.92 | air |  |
| 7 | infinity | 2.5 | air |  |
| 8 | infinity | 2.5 | air | stop |
| 9 | infinity | 0.1 | air |  |
| 10 | 50.71 | 3 | 1.694 / 53.2 | element 4 |
| 11 | -14.49 | 0.2 | air |  |
| 12 | 14.39 | 2.95 | 1.595 / 67.7 | element 5 |
| 13 | -7.3 | 0.81 | 2.001 / 29.1 | element 6 |
| 14 | 302.78 | 2.4 | air |  |
| 15 | 74.69 | 6 | 1.536 / 56 | element 7, asphere |
| 16 | -95.42 | 1.6 | air | asphere |
| 17 | infinity | 1.08 | 1.517 / 64.2 |  |
| 18 | infinity | 0.96 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.03505 | -2.866E-04 | -2.441E-06 | -1.584E-09 | 3.108E-10 | -1.95E-12 |
| 2 | 0 | -4.241E-04 | -6.171E-06 | 4.986E-07 | -1.593E-08 | 2.373E-10 |
| 15 | 1 | 9.04E-05 | 1.135E-05 | -7.992E-07 | 3.482E-08 | -4.734E-10 |
| 16 | 0 | -4.157E-03 | 1.812E-04 | -4.979E-06 | 8.383E-08 | -5.717E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.6 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
