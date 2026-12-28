# Camera lens, 21 elements, 72.045 mm, f/2.91

- lens: US12800891B2/table-19
- source: US12800891B2
- example: Table 19, TABLE-US-00019 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.045
- f_number: 2.91
- half_field_deg: 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging apparatus". It has 21
elements and 6 aspheric surfaces. The focal length is 72.045 mm at f/2.91, with a half field of 16.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.4017 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.965 | 1.5 | 1.8061 / 33.27 | element 1 |
| 2 | 93.1291 | 6.8201 | 1.497 / 81.61 | element 2 |
| 3 | -1483.955 | 0.2 | air |  |
| 4 | 80.4637 | 6.8272 | 1.437 / 95.1 | element 3 |
| 5 | 622.0322 | 1 | air |  |
| 6 | 45.2633 | 4.9255 | 1.72047 / 34.71 | element 4 |
| 7 | -2246.0592 | 0.2 | air |  |
| 8 | 218.4195 | 1.2 | 1.755 / 52.32 | element 5 |
| 9 | 25.8982 | 4.5749 | air |  |
| 10 | 423.8887 | 1 | 1.6516 / 58.54 | element 6 |
| 11 | 61.1858 | 0.8585 | air |  |
| 12 | 35.3924 | 2.9693 | 1.92119 / 23.96 | element 7 |
| 13 | 64.2551 | 4.357 | air |  |
| 14 | -43.3331 | 1.1 | 1.90043 / 37.37 | element 8 |
| 15 | -443.4062 | 27.0392 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 49.323 | 4.8151 | 1.72916 / 54.67 | element 9 |
| 18 | -156.5041 | 0.2 | air |  |
| 19 | 35.8156 | 1 | 1.85451 / 25.15 | element 10 |
| 20 | 21.2043 | 4.942 | 1.59282 / 68.62 | element 11 |
| 21 | 51.5391 | 4.6542 | air |  |
| 22 | -124.363 | 0.9 | 1.65412 / 39.68 | element 12 |
| 23 | 26.9786 | 3.0622 | 1.92119 / 23.96 | element 13 |
| 24 | 47.4703 | 1.5 | air |  |
| 25 | 46.6724 | 7.1903 | 1.59282 / 68.62 | element 14 |
| 26 | -24.0601 | 1.1 | 1.91082 / 35.25 | element 15 |
| 27 | 274.6914 | 2.5464 | air |  |
| 28 | 55.2152 | 5.8899 | 1.85108 / 40.12 | element 16, asphere |
| 29 | -46.4995 | 4.238 | air | asphere |
| 30 | 142.49 | 1.9607 | 1.92286 / 20.88 | element 17 |
| 31 | -2722.4094 | 0.8 | 1.755 / 52.32 | element 18 |
| 32 | 29.9088 | 15.816 | air |  |
| 33 | 1000 | 4.2 | 1.58313 / 59.38 | element 19, asphere |
| 34 | -95.7047 | 3.1299 | air | asphere |
| 35 | 833.2418 | 5 | 1.58144 / 40.75 | element 20 |
| 36 | -53.6976 | 8.162 | air |  |
| 37 | -20.3984 | 1.8 | 1.85108 / 40.12 | element 21, asphere |
| 38 | -47.8222 | 20.0217 | air | asphere |
| 39 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 40 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 28 | 0 | -7.55407E-06 | 3.96744E-10 | -1.82657E-11 | 4.77371E-14 |
| 29 | 0 | 1.09067E-06 | -5.5285E-09 | -1.25618E-11 | 3.791E-14 |
| 33 | 0 | 1.76477E-05 | -1.32309E-08 | 1.09732E-10 | -3.97701E-13 |
| 34 | 0 | 1.57694E-05 | -9.35953E-09 | 1.23267E-10 | -5.07279E-13 |
| 37 | 0 | 4.54689E-05 | -5.99527E-08 | 1.64503E-10 | -1.85355E-13 |
| 38 | 0 | 2.75334E-05 | -6.79104E-08 | 1.3059E-10 | -1.61915E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.0452 | mm | 0.288 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.4017 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
