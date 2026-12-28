# Camera lens, 18 elements, 88.78 mm, f/1.44

- lens: US11061207B2/example-1
- source: US11061207B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 88.78
- f_number: 1.44
- half_field_deg: 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
18 elements and 2 aspheric surfaces. The focal length is 88.78 mm at f/1.44, with a half field of
16.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.5121 | 6.07 | 2.00272 / 19.32 | element 1 |
| 2 | 366.2734 | 0.15 | air |  |
| 3 | 56.9581 | 5.02 | 1.497 / 81.54 | element 2 |
| 4 | 85.1608 | 3.01 | air |  |
| 5 | 139.1324 | 2 | 1.62588 / 35.7 | element 3 |
| 6 | 48.2057 | 7.3 | air |  |
| 7 | 300.1002 | 4.42 | 1.8707 / 40.73 | element 4 |
| 8 | -178.4202 | 1.7 | 1.89286 / 20.36 | element 5 |
| 9 | 83.8883 | 0.85 | air |  |
| 10 | 89.1431 | 3.8 | 1.90366 / 31.31 | element 6 |
| 11 | 215.0735 | 4 | air |  |
| 12 | infinity | 19.85 | air | stop |
| 13 | 64.5283 | 4.35 | 2.00272 / 19.32 | element 7 |
| 14 | 157.7263 | 0.15 | air |  |
| 15 | 68.5197 | 8.61 | 1.497 / 81.54 | element 8 |
| 16 | -108.3719 | 1.58 | 1.74077 / 27.79 | element 9 |
| 17 | 50.0387 | 11.61 | air |  |
| 18 | -36.5058 | 2.47 | 1.80518 / 25.42 | element 10 |
| 19 | 172.0887 | 9.78 | 1.6516 / 58.55 | element 11 |
| 20 | -57.2894 | 0.15 | air |  |
| 21 | -222.3325 | 4.93 | 1.95906 / 17.47 | element 12 |
| 22 | -72.2361 | 0.15 | air |  |
| 23 | 127.8942 | 9.67 | 1.497 / 81.54 | element 13 |
| 24 | -84.2783 | 1.75 | air |  |
| 25 | 72.5446 | 8.68 | 1.816 / 46.62 | element 14 |
| 26 | -381.6845 | 0.1 | air |  |
| 27 | 736.9216 | 1.85 | 1.673 / 38.26 | element 15 |
| 28 | 61.353 | 3.99 | 2.001 / 29.13 | element 16 |
| 29 | 112.7966 | 0.56 | air |  |
| 30 | 120.9918 | 1.66 | 1.69895 / 30.13 | element 17 |
| 31 | 43.6313 | 6.35 | air |  |
| 32 | 172.7774 | 2 | 1.80139 / 45.45 | element 18, asphere |
| 33 | 86.4861 | 33.29 | air | asphere |
| 34 | infinity | 3.3 | 1.5168 / 64.2 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 32 | 0 | -3.0390996E-06 | 8.5559839E-09 | -8.9853874E-10 | 5.0779792E-12 | 5.6600127E-13 | 8.0666908E-15 | -1.6466657E-16 |
| 33 | 0 | -5.6923108E-07 | -4.7171599E-08 | 2.0893634E-09 | 8.6887734E-12 | -6.8621242E-13 | -1.038668E-14 | 3.7514096E-16 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 32 | -9.2023746E-18 | -4.8010897E-20 | 1.2851357E-20 | 7.8463379E-22 | 2.475632E-23 | 2.2035968E-25 | -2.7237162E-26 |
| 33 | 2.5176536E-17 | 7.2652834E-19 | 7.6996358E-21 | -3.1223701E-22 | -1.6889951E-23 | -1.6232796E-25 | 2.342608E-26 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 32 | -1.9786792E-27 | -6.2035578E-29 | 1.3918273E-30 |
| 33 | 1.4923925E-27 | 1.1108692E-29 | -5.9644862E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 88.78 | mm | 0.355 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
