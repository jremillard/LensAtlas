# Wide-angle lens, 12 elements, 12.37 mm, f/1.41

- lens: US9958653B2/example-3
- source: US9958653B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.37
- f_number: 1.41
- half_field_deg: 45.85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical
apparatus including the same". It has 12 elements and 6 aspheric surfaces. The focal length is 12.37
mm at f/1.41, with a half field of 45.85 degrees.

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
- Half field: 45.855 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 1.5 | 1.59522 / 67.74 | element 1 |
| 2 | 13.648 | 7.82 | air |  |
| 3 | 92.631 | 1 | 1.497 / 81.61 | element 2, asphere |
| 4 | 15.753 | 4.52 | air | asphere |
| 5 | 62.631 | 3.78 | 2.001 / 29.13 | element 3 |
| 6 | -43.739 | 1 | 1.43875 / 94.93 | element 4 |
| 7 | 1300.324 | 9.4 | air |  |
| 8 | -152.146 | 1.2 | 1.80518 / 25.42 | element 5 |
| 9 | 16.49 | 5.57 | 1.497 / 81.61 | element 6 |
| 10 | -54.381 | 4.05 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 50.45 | 4.38 | 2.001 / 29.13 | element 7 |
| 13 | -32.93 | 0.4 | air |  |
| 14 | 34.206 | 5.53 | 1.59522 / 67.74 | element 8 |
| 15 | -20.364 | 1.2 | 1.84666 / 23.78 | element 9 |
| 16 | 232.456 | 2.32 | air |  |
| 17 | 107.461 | 1.2 | 1.72903 / 54.04 | element 10, asphere |
| 18 | 18.009 | 6.43 | air | asphere |
| 19 | 46.207 | 5.77 | 1.72903 / 54.04 | element 11, asphere |
| 20 | -15.866 | 0.4 | air | asphere |
| 21 | -35.028 | 1 | 1.84666 / 23.78 | element 12 |
| 22 | -267.948 | 11.35 | air |  |
| 23 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.36094E-05 | -6.27185E-08 | 0 |
| 4 | 0 | -4.47225E-05 | -2.03357E-07 | -4.22299E-10 |
| 17 | 0 | 1.20627E-05 | -2.61967E-07 | 8.60374E-10 |
| 18 | 0 | 3.74036E-05 | -2.14913E-07 | 0 |
| 19 | 0 | 5.78649E-06 | 8.61366E-08 | -2.43718E-10 |
| 20 | 0 | 6.44174E-05 | -3.77935E-08 | 5.92557E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.37 | mm | 0.0495 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.855 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
