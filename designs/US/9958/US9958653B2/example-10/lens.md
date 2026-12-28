# Camera lens, 14 elements, 17.27 mm, f/1.29

- lens: US9958653B2/example-10
- source: US9958653B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.27
- f_number: 1.29
- half_field_deg: 36.47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical apparatus
including the same". It has 14 elements and 4 aspheric surfaces. The focal length is 17.27 mm at
f/1.29, with a half field of 36.47 degrees.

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
- Half field: 36.465 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.574 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 15.584 | 8.5 | air |  |
| 3 | -659.095 | 1.2 | 1.497 / 81.61 | element 2, asphere |
| 4 | 25.626 | 1.71 | air | asphere |
| 5 | 29.244 | 6.27 | 2.00069 / 25.46 | element 3 |
| 6 | -34.706 | 1.2 | 1.58144 / 40.75 | element 4 |
| 7 | 23.314 | 4.79 | air |  |
| 8 | -26.565 | 1.2 | 1.85478 / 24.8 | element 5 |
| 9 | 25.266 | 6.29 | 1.6968 / 55.53 | element 6 |
| 10 | -35.206 | 0.2 | air |  |
| 11 | 61.09 | 4.37 | 1.72916 / 54.68 | element 7 |
| 12 | -42.527 | 0.2 | air |  |
| 13 | 49.281 | 5 | 1.6968 / 55.53 | element 8 |
| 14 | -104.266 | 1.5 | 1.85478 / 24.8 | element 9 |
| 15 | -156.094 | 0.6 | air |  |
| 16 | infinity | 3.4 | air | stop |
| 17 | 113.215 | 1.2 | 1.854 / 40.39 | element 10, asphere |
| 18 | 24.921 | 9.08 | air | asphere |
| 19 | 67.113 | 3.7 | 1.72916 / 54.68 | element 11 |
| 20 | -45.208 | 0.2 | air |  |
| 21 | 29.445 | 4.61 | 2.001 / 29.13 | element 12 |
| 22 | -60.934 | 1.2 | 1.85478 / 24.8 | element 13 |
| 23 | 19.276 | 1.83 | air |  |
| 24 | 37.289 | 2.7 | 1.72916 / 54.68 | element 14 |
| 25 | 2981.268 | 11.34 | air |  |
| 26 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.71558E-05 | -1.08272E-08 | -3.91577E-11 |
| 4 | 0 | -2.61471E-06 | -3.46749E-08 | 1.55161E-11 |
| 17 | 0 | -6.0099E-06 | 5.45326E-09 | 0 |
| 18 | 0 | -1.4504E-09 | 6.67983E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.27 | mm | 0.0691 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.465 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
