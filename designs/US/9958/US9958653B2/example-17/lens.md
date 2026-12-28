# Camera lens, 13 elements, 14.43 mm, f/1.28

- lens: US9958653B2/example-17
- source: US9958653B2
- example: Example 17, TABLE-US-00017 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.43
- f_number: 1.28
- half_field_deg: 40.19
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical apparatus
including the same". It has 13 elements and 6 aspheric surfaces. The focal length is 14.43 mm at
f/1.28, with a half field of 40.19 degrees.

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
- Half field: 40.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.666 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 17.381 | 4 | air |  |
| 3 | 26.13 | 1.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 14.593 | 5.45 | air | asphere |
| 5 | 36.407 | 5.7 | 2.001 / 29.14 | element 3 |
| 6 | -43 | 1.07 | 1.51633 / 64.14 | element 4 |
| 7 | 17.284 | 6.73 | air |  |
| 8 | -16.026 | 1.2 | 1.85478 / 24.8 | element 5 |
| 9 | 31.874 | 5.8 | 1.72916 / 54.68 | element 6 |
| 10 | -24.566 | 1.4 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 74.674 | 5.36 | 2.001 / 29.14 | element 7 |
| 13 | -35.918 | 0.4 | air |  |
| 14 | 38.381 | 7.78 | 1.497 / 81.61 | element 8 |
| 15 | -21.723 | 1.2 | 2.001 / 29.14 | element 9 |
| 16 | -51.835 | 2.1 | air |  |
| 17 | -876.835 | 1.9 | 1.497 / 81.61 | element 10, asphere |
| 18 | 4834.356 | 1.01 | 1.88202 / 37.22 | element 11 |
| 19 | 34.099 | 6.79 | air | asphere |
| 20 | 26.746 | 7.9 | 1.59201 / 67.02 | element 12, asphere |
| 21 | -19.467 | 2.1 | air | asphere |
| 22 | -101.033 | 1.5 | 1.85478 / 24.8 | element 13 |
| 23 | 665.463 | 11.44 | air |  |
| 24 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.02491E-05 | -2.96892E-07 | 7.24372E-10 |
| 4 | 0 | 2.08903E-05 | -3.62573E-07 | -1.14396E-10 |
| 17 | 0 | 4.34401E-05 | -7.16017E-08 | 2.37592E-10 |
| 19 | 0 | 2.76916E-05 | -1.05004E-08 | 3.38439E-11 |
| 20 | 0 | -1.95186E-05 | 2.00819E-08 | -8.54673E-12 |
| 21 | 0 | 4.36333E-05 | -5.29835E-08 | 2.2944E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.43 | mm | 0.0577 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.19 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
