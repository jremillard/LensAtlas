# Camera lens, 20 elements, 34 mm, f/1.23

- lens: US11835790B2/example-4
- source: US11835790B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34
- f_number: 1.23
- half_field_deg: 32.47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 20 elements and 4 aspheric surfaces. The focal length is 34 mm at f/1.23,
with a half field of 32.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -155.827 | 2.5 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 30.791 | 8.58 | air | asphere |
| 3 | 203.527 | 4.22 | 1.883 / 40.8 | element 2 |
| 4 | -235.444 | 10.28 | air |  |
| 5 | -35.286 | 2.2 | 1.65412 / 39.7 | element 3 |
| 6 | 257.425 | 10.93 | 1.883 / 40.8 | element 4 |
| 7 | -47.57 | 1.28 | air |  |
| 8 | -40.647 | 2.5 | 1.80518 / 25.4 | element 5 |
| 9 | -70.753 | 0.2 | air |  |
| 10 | 102.944 | 6.95 | 1.83481 / 42.7 | element 6 |
| 11 | -114.773 | 11.5 | air |  |
| 12 | 74.35 | 6.09 | 1.8515 / 40.8 | element 7 |
| 13 | -178.888 | 0.29 | air |  |
| 14 | -210.368 | 9.7 | 1.53775 / 74.7 | element 8 |
| 15 | -39.263 | 1.81 | 1.66565 / 35.6 | element 9 |
| 16 | 98.428 | 2.73 | air |  |
| 17 | infinity | 4.39 | air | stop |
| 18 | -128.906 | 1.2 | 1.66565 / 35.6 | element 10 |
| 19 | 20.291 | 1 | 1.60401 / 20.8 | element 11 |
| 20 | 21.09 | 11.43 | 1.59522 / 67.7 | element 12 |
| 21 | -95.183 | 1.83 | air |  |
| 22 | -43.439 | 1.52 | 1.66565 / 35.6 | element 13 |
| 23 | -121.074 | 0.2 | air |  |
| 24 | 55.022 | 7.06 | 1.95375 / 32.3 | element 14 |
| 25 | -63.321 | 0.2 | air |  |
| 26 | -453.193 | 4.16 | 1.497 / 81.5 | element 15 |
| 27 | -49.717 | 1.5 | 1.69895 / 30.1 | element 16 |
| 28 | 199.954 | 1.61 | air |  |
| 29 | -199.896 | 1.5 | 1.64769 / 33.8 | element 17 |
| 30 | 44.386 | 2.9 | 1.883 / 40.8 | element 18 |
| 31 | 65.502 | 1.99 | air |  |
| 32 | 73.742 | 4.02 | 1.854 / 40.4 | element 19, asphere |
| 33 | -451.77 | 1.68 | air | asphere |
| 34 | 200.774 | 3 | 1.72916 / 54.7 | element 20 |
| 35 | 317.592 | 15 | air |  |
| 36 | infinity | 1.3 | 1.559 / 60 |  |
| 37 | infinity | 0.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.90556E-06 | -3.41974E-11 | 6.30171E-13 | 0 |
| 2 | 0 | -2.51957E-06 | -2.91073E-09 | 1.394E-12 | 0 |
| 32 | 0 | -6.53142E-06 | -1.67754E-08 | -9.2042E-11 | 2.98649E-13 |
| 33 | 0 | 1.8609E-06 | -1.46972E-08 | -8.40862E-11 | 2.93268E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34 | mm | 0.136 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 16.49 | mm | 0.066 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
