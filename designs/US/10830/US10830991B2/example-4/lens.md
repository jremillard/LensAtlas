# Camera lens, 13 elements, 16.9 mm, f/1.43

- lens: US10830991B2/example-4
- source: US10830991B2
- example: Example 4, TABLE-US-00005 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.9
- f_number: 1.43
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 13 elements and 3 aspheric surfaces. The focal length is 16.9 mm
at f/1.43, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.262 | 2 | 1.51633 / 64.14 | element 1 |
| 2 | 15.444 | 11.63 | air | asphere |
| 3 | -19.694 | 1.5 | 1.71545 / 33.68 | element 2 |
| 4 | 117.851 | 3.59 | 1.98617 / 28.6 | element 3 |
| 5 | -24.191 | 5.59 | air |  |
| 6 | -19.486 | 3.35 | 1.66041 / 58.22 | element 4 |
| 7 | -13.479 | 1.5 | 1.738 / 32.26 | element 5 |
| 8 | -5708.705 | 3 | 1.87667 / 33.26 | element 6 |
| 9 | -44.786 | 0.4 | air |  |
| 10 | 94.919 | 4.17 | 1.84666 / 23.78 | element 7 |
| 11 | -65.478 | 1.2 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 39.903 | 4.34 | 1.72916 / 54.68 | element 8 |
| 14 | -132.248 | 0.41 | air |  |
| 15 | 32.534 | 5.92 | 1.72916 / 54.68 | element 9 |
| 16 | -33.075 | 1.5 | 1.84666 / 23.78 | element 10 |
| 17 | 20.135 | 8.91 | air |  |
| 18 | -576.372 | 2 | 1.88202 / 37.22 | element 11, asphere |
| 19 | 208.102 | 3.84 | air | asphere |
| 20 | 189.054 | 6.01 | 1.72916 / 54.68 | element 12 |
| 21 | -19.946 | 2.1 | air |  |
| 22 | 112.017 | 2 | 1.85478 / 24.8 | element 13 |
| 23 | 83.482 | 10.65 | air |  |
| 24 | infinity | 4 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.926 | 1.98735E-05 | 2.12872E-08 | 0 |
| 18 | 0 | -5.87962E-05 | -3.15433E-07 | 5.54064E-10 |
| 19 | 0 | -9.13484E-06 | -2.28819E-07 | 1.25592E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.9 | mm | 0.0676 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.0 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
