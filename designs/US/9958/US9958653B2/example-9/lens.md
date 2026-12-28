# Camera lens, 12 elements, 24.74 mm, f/1.29

- lens: US9958653B2/example-9
- source: US9958653B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.74
- f_number: 1.29
- half_field_deg: 24.41
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical apparatus
including the same". It has 12 elements and 5 aspheric surfaces. The focal length is 24.74 mm at
f/1.29, with a half field of 24.41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.266 | 1.5 | 1.51633 / 64.14 | element 1 |
| 2 | 25.717 | 3.68 | air | asphere |
| 3 | 60.055 | 3.25 | 2.001 / 29.13 | element 2 |
| 4 | 549.816 | 0.4 | air |  |
| 5 | 25.75 | 4.3 | 2.001 / 29.13 | element 3 |
| 6 | 73.371 | 2.59 | 1.69895 / 30.13 | element 4 |
| 7 | 15.387 | 10.67 | air |  |
| 8 | -16.516 | 1.2 | 1.72825 / 28.46 | element 5 |
| 9 | 31.039 | 8 | 1.497 / 81.61 | element 6 |
| 10 | -22.028 | 1.4 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 110.34 | 5.84 | 2.001 / 29.13 | element 7 |
| 13 | -36.817 | 0.4 | air |  |
| 14 | 32.663 | 7.08 | 1.72916 / 54.68 | element 8 |
| 15 | -38.391 | 1.2 | 2.00069 / 25.46 | element 9 |
| 16 | 148.534 | 2.1 | air |  |
| 17 | 59.611 | 1.2 | 1.7432 / 49.34 | element 10, asphere |
| 18 | 20.525 | 7.68 | air | asphere |
| 19 | 73.228 | 5.69 | 1.497 / 81.61 | element 11, asphere |
| 20 | -19.916 | 0.4 | air | asphere |
| 21 | 23.197 | 2 | 2.001 / 29.13 | element 12 |
| 22 | 20.305 | 14.24 | air |  |
| 23 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.54908E-06 | -1.26063E-08 | 2.84478E-11 | -9.00492E-14 |
| 17 | 0 | 2.0777E-06 | -1.50101E-07 | 3.10129E-10 | 0 |
| 18 | 0 | 1.40527E-05 | -1.50608E-07 | -2.9706E-11 | 4.02049E-13 |
| 19 | 0 | 1.4489E-06 | 4.50889E-08 | -1.12829E-10 | 0 |
| 20 | 0 | 2.07584E-05 | -6.95062E-09 | 1.34767E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.74 | mm | 0.099 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
