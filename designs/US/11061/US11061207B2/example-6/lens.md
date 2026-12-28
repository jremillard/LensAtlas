# Camera lens, 18 elements, 88.77 mm, f/1.44

- lens: US11061207B2/example-6
- source: US11061207B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 88.77
- f_number: 1.44
- half_field_deg: 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
18 elements and 2 aspheric surfaces. The focal length is 88.77 mm at f/1.44, with a half field of
16.4 degrees.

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
- Half field: 16.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.7845 | 6.18 | 2.00272 / 19.32 | element 1 |
| 2 | 399.0308 | 0.15 | air |  |
| 3 | 56.4233 | 5 | 1.497 / 81.54 | element 2 |
| 4 | 80.6266 | 3.14 | air |  |
| 5 | 147.2669 | 2 | 1.62588 / 35.7 | element 3 |
| 6 | 48.5271 | 7.3 | air |  |
| 7 | 359.3174 | 4.72 | 1.8707 / 40.73 | element 4 |
| 8 | -146.2927 | 1.71 | 1.89286 / 20.36 | element 5 |
| 9 | 87.0089 | 3.8 | 1.90366 / 31.31 | element 6 |
| 10 | 218.6924 | 4 | air |  |
| 11 | infinity | 19.92 | air | stop |
| 12 | 65.8202 | 4.5 | 2.00272 / 19.32 | element 7 |
| 13 | 178.7695 | 0.15 | air |  |
| 14 | 62.6973 | 8.51 | 1.4139 / 100.82 | element 8 |
| 15 | -132.5748 | 1.5 | 1.74077 / 27.79 | element 9 |
| 16 | 50.619 | 11.86 | air |  |
| 17 | -36.4145 | 2.64 | 1.80809 / 22.76 | element 10 |
| 18 | 195.9083 | 9.22 | 1.67003 / 47.23 | element 11 |
| 19 | -55.6527 | 0.15 | air |  |
| 20 | -225.1532 | 4.89 | 1.98613 / 16.48 | element 12 |
| 21 | -74.5255 | 0.15 | air |  |
| 22 | 127.3053 | 9.65 | 1.497 / 81.54 | element 13 |
| 23 | -86.5913 | 1.75 | air |  |
| 24 | 75.1724 | 8.7 | 1.816 / 46.62 | element 14 |
| 25 | -310.6693 | 0.1 | air |  |
| 26 | -6875.4505 | 1.76 | 1.673 / 38.26 | element 15 |
| 27 | 60.5897 | 4.09 | 2.001 / 29.13 | element 16 |
| 28 | 112.1781 | 0.57 | air |  |
| 29 | 123.7685 | 2.67 | 1.69895 / 30.13 | element 17 |
| 30 | 43.268 | 5.89 | air |  |
| 31 | 127.8782 | 2.09 | 1.80139 / 45.45 | element 18, asphere |
| 32 | 83.2315 | 33.37 | air | asphere |
| 33 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 34 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 31 | 0 | -3.1272446E-06 | -1.3711463E-09 | -1.209313E-09 | 6.3897283E-13 | 5.2782696E-13 | 8.5611223E-15 | -8.8801344E-17 |
| 32 | 0 | -9.1735147E-07 | -5.4182198E-08 | 1.7073127E-09 | 6.6513112E-14 | -7.469166E-13 | -5.1247042E-15 | 6.8981422E-16 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 31 | -3.8681636E-18 | 2.1089784E-19 | 2.3574859E-20 | 1.1249124E-21 | 3.2188386E-23 | 2.2554743E-25 | -3.7019799E-26 |
| 32 | 3.626329E-17 | 7.9594354E-19 | 1.0312891E-20 | -2.6184565E-22 | -1.6985732E-23 | -2.5468088E-25 | 2.2647029E-26 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 31 | -2.5575427E-27 | -7.8644346E-29 | 1.747173E-30 |
| 32 | 1.7235093E-27 | 1.9765753E-29 | -6.361919E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 88.77 | mm | 0.355 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
