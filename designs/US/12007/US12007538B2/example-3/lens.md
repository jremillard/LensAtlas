# Camera lens, 14 elements, 34.99 mm, f/1.42

- lens: US12007538B2/example-3
- source: US12007538B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.99
- f_number: 1.42
- half_field_deg: 31.73
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus, and
image pickup system". It has 14 elements and 5 aspheric surfaces. The focal length is 34.99 mm at
f/1.42, with a half field of 31.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.381 | 1.8 | 1.59655 / 63.7 | element 1 |
| 2 | 27.966 | 5.93 | air |  |
| 3 | 71.846 | 8.57 | 2.0009 / 28.4 | element 2 |
| 4 | -99.476 | 1.5 | 1.62153 / 27.8 | element 3 |
| 5 | 100.6 | 5 | air |  |
| 6 | -80 | 1.5 | 1.59042 / 30.5 | element 4 |
| 7 | 116.123 | 5 | air |  |
| 8 | 98.356 | 5 | 1.77416 / 46 | element 5 |
| 9 | -163.549 | 5 | air |  |
| 10 | -38.279 | 2 | 1.61159 / 28.8 | element 6 |
| 11 | 50.205 | 8.66 | 1.7295 / 54.6 | element 7 |
| 12 | -48.242 | 5 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 31.021 | 7.98 | 1.72916 / 54.7 | element 8, asphere |
| 15 | -433.173 | 0.1 | air |  |
| 16 | 50.169 | 4.54 | 1.95906 / 17.5 | element 9 |
| 17 | -287.517 | 1.5 | 1.86334 / 23.8 | element 10 |
| 18 | 29.408 | 11.8 | air | asphere |
| 19 | -23.235 | 1.5 | 1.70634 / 23.1 | element 11 |
| 20 | -218.967 | 0.1 | air |  |
| 21 | 117.247 | 6.46 | 1.82583 / 39.7 | element 12, asphere |
| 22 | -24.94 | 2 | air | asphere |
| 23 | -45.009 | 4.9 | 1.44171 / 87.9 | element 13 |
| 24 | -23.041 | 0.33 | air |  |
| 25 | -35.162 | 1.5 | 2.001 / 29.1 | element 14, asphere |
| 26 | -200 | 12.45 | air |  |
| 27 | infinity | 1.6 | 1.51633 / 64.2 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | 2.20851E-06 | 4.36996E-11 | 1.89636E-12 | -1.14969E-14 |
| 18 | 0 | 1.04852E-05 | 1.54221E-08 | 1.42616E-10 | 0 |
| 21 | 0 | -3.13712E-06 | 2.68864E-08 | 0 | 0 |
| 22 | 0 | 1.33639E-05 | 3.62501E-09 | 9.04413E-11 | 0 |
| 25 | 0.906819 | -7.09774E-06 | -4.38224E-09 | -6.51962E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.99 | mm | 0.14 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.51 | mm | 0.058 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.73 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.5816): the printed height is that without distortion.
