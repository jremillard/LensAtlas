# Camera lens, 14 elements, 29.079 mm, f/1.03

- lens: US11841486B2/example-14
- source: US11841486B2
- example: Example 14, TABLE-US-00050 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.079
- f_number: 1.03
- half_field_deg: 26.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements and 2 aspheric surfaces. The focal length is 29.079 mm at f/1.03, with a half field of
26.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -741.84965 | 4.557 | 2.00001 / 16.35 | element 1 |
| 2 | -133.27267 | 2.137 | air |  |
| 3 | -88.69549 | 2 | 1.51957 / 51.33 | element 2 |
| 4 | 30.12135 | 17.951 | air |  |
| 5 | -43.59777 | 1.86 | 1.7222 / 28.89 | element 3 |
| 6 | 50.07951 | 14.509 | 1.99166 / 26.42 | element 4 |
| 7 | -73.94447 | 0.2 | air |  |
| 8 | 102.81602 | 12.918 | 1.72183 / 55.41 | element 5 |
| 9 | -47.50103 | 2.02 | 1.96573 / 16.71 | element 6 |
| 10 | -188.35959 | 0.1 | air |  |
| 11 | 282.52887 | 4.513 | 1.43875 / 94.66 | element 7 |
| 12 | -146.67361 | 0.01 | air |  |
| 13 | 51.37757 | 3.531 | 1.59522 / 67.73 | element 8 |
| 14 | 63.46607 | 6.5 | air |  |
| 15 | 49.8244 | 5 | 2.00001 / 15 | element 9 |
| 16 | 197.53926 | 0.25 | air |  |
| 17 | 27.63615 | 9.109 | 1.59522 / 67.73 | element 10 |
| 18 | -134.79322 | 1.55 | 1.8537 / 22.31 | element 11 |
| 19 | 18.23355 | 5.5 | air |  |
| 20 | infinity | 5.487 | air | stop |
| 21 | -18.30655 | 1.5 | 1.63029 / 39.17 | element 12 |
| 22 | -48.92302 | 5.529 | 1.48984 / 65.39 | element 13 |
| 23 | -24.64229 | 0.1 | air |  |
| 24 | 56.8924 | 6 | 1.79341 / 48.66 | element 14, asphere |
| 25 | -36.65031 | 16.342 | air | asphere |
| 26 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 24 | 0 | -1.6809135E-06 | -2.1517689E-07 | 9.2942401E-09 | -2.1073323E-10 | 2.8305897E-12 | -2.3236997E-14 | 1.1475262E-16 |
| 25 | 0 | 8.5774318E-06 | -2.0857403E-07 | 6.7208947E-09 | -1.2334691E-10 | 1.3706654E-12 | -9.4138699E-15 | 3.9270429E-17 |

| surface | A18 | A20 |
|---|---|---|
| 24 | -3.1366558E-19 | 3.6536989E-22 |
| 25 | -9.1668061E-20 | 9.2574233E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.079 | mm | 0.116 | printed | TABLE-US-00050 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
