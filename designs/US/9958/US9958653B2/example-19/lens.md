# Camera lens, 13 elements, 14.43 mm, f/1.28

- lens: US9958653B2/example-19
- source: US9958653B2
- example: Example 19, TABLE-US-00019 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.43
- f_number: 1.28
- half_field_deg: 41.34
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical apparatus
including the same". It has 13 elements and 6 aspheric surfaces. The focal length is 14.43 mm at
f/1.28, with a half field of 41.34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.008 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 17.046 | 4 | air |  |
| 3 | 22.438 | 1.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 13.681 | 4.48 | air | asphere |
| 5 | 34.466 | 4.65 | 2.001 / 29.14 | element 3 |
| 6 | -62.294 | 1 | 1.72916 / 54.68 | element 4 |
| 7 | 19.42 | 6.87 | air |  |
| 8 | -14.34 | 1.2 | 1.85478 / 24.8 | element 5 |
| 9 | 95.953 | 5.47 | 1.72916 / 54.68 | element 6 |
| 10 | -22.6 | 0.4 | air |  |
| 11 | 293.755 | 5.06 | 2.001 / 29.14 | element 7 |
| 12 | -29.371 | 0.4 | air |  |
| 13 | 39.907 | 7.06 | 1.72916 / 54.68 | element 8 |
| 14 | -24.36 | 1.2 | 2.001 / 29.14 | element 9 |
| 15 | -106.741 | 1 | air |  |
| 16 | infinity | 4.1 | air | stop |
| 17 | 59.258 | 1.2 | 1.88202 / 37.22 | element 10, asphere |
| 18 | 22.886 | 8.66 | air | asphere |
| 19 | 33.671 | 6.24 | 1.497 / 81.61 | element 11, asphere |
| 20 | -22.429 | 2.1 | air | asphere |
| 21 | 288.426 | 1.5 | 1.85478 / 24.8 | element 12 |
| 22 | 42.487 | 3.57 | 1.72916 / 54.68 | element 13 |
| 23 | -112.933 | 11.29 | air |  |
| 24 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 5.55439E-05 | -3.8981E-07 | 7.66562E-10 |
| 4 | 0 | 5.4431E-05 | -4.20176E-07 | -3.46582E-10 |
| 17 | 0 | -4.4882E-06 | 1.23396E-07 | -3.36602E-10 |
| 18 | 0 | -5.47399E-07 | 1.13967E-07 | -2.33908E-10 |
| 19 | 0 | -9.41048E-06 | 1.43643E-08 | -5.00206E-11 |
| 20 | 0 | 2.60519E-05 | -2.74315E-08 | 5.37828E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.43 | mm | 0.0577 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.34 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
