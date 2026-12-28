# Camera lens, 17 elements, 32.032 mm, f/1.03

- lens: US12287457B2/example-10
- source: US12287457B2
- example: Example 10, TABLE-US-00035 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.032
- f_number: 1.03
- half_field_deg: 24.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
17 elements and 2 aspheric surfaces. The focal length is 32.032 mm at f/1.03, with a half field of
24.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -198.0557 | 2 | 1.95906 / 17.47 | element 1 |
| 2 | 51.79154 | 10 | air |  |
| 3 | -61.60893 | 1.86 | 1.738 / 32.33 | element 2 |
| 4 | 57.8186 | 11.903 | 2.00069 / 25.46 | element 3 |
| 5 | -92.70808 | 0.1 | air |  |
| 6 | 98.13867 | 8 | 1.95906 / 17.47 | element 4 |
| 7 | -109.33134 | 0.279 | air |  |
| 8 | -97.29052 | 1.6 | 1.80518 / 25.42 | element 5 |
| 9 | 82.01343 | 1.553 | air |  |
| 10 | 132.36119 | 11.911 | 1.6516 / 58.55 | element 6 |
| 11 | -45.0799 | 2 | 1.69895 / 30.13 | element 7 |
| 12 | -153.2198 | 0.1 | air |  |
| 13 | 89.53845 | 5.578 | 1.6968 / 55.53 | element 8 |
| 14 | -1425.83483 | 0.01 | air |  |
| 15 | 50.07892 | 4.697 | 1.7725 / 49.6 | element 9 |
| 16 | 89.01209 | 0.25 | air |  |
| 17 | 30.3079 | 11.5 | 1.816 / 46.62 | element 10 |
| 18 | 299.78356 | 1.01 | 1.69895 / 30.13 | element 11 |
| 19 | 51.07743 | 0.693 | air |  |
| 20 | 65.03714 | 1.3 | 1.8 / 29.84 | element 12 |
| 21 | 19.10902 | 7 | air |  |
| 22 | infinity | 8.946 | air | stop |
| 23 | -24.84133 | 1.7 | 1.8061 / 40.73 | element 13, asphere |
| 24 | -43.76209 | 0.1 | air | asphere |
| 25 | 107.95598 | 7.4 | 1.816 / 46.62 | element 14 |
| 26 | -17.70538 | 1.22 | 1.78472 / 25.68 | element 15 |
| 27 | 56.53761 | 7.6 | 1.883 / 39.22 | element 16 |
| 28 | -32.29418 | 1.5 | air |  |
| 29 | 180 | 1.4 | 1.9165 / 31.6 | element 17 |
| 30 | 200 | 11 | air |  |
| 31 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 32 | infinity | 1.31 | air |  |
| 33 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 34 | infinity | 1.122 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 23 | 0 | 4.5607461E-05 | 1.1181524E-05 | -3.0792745E-06 | 2.3124432E-07 | 2.128356E-08 | -3.2283627E-09 | -4.6935616E-11 |
| 24 | 0 | 5.8759869E-05 | 9.370854E-06 | -2.7067386E-06 | 1.4621555E-07 | 6.4583352E-08 | -1.0878003E-08 | -6.8688388E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 23 | -2.5204722E-11 | 5.4993438E-12 | 5.8716329E-13 | -1.1569406E-13 | -1.3487895E-15 | 8.4031933E-16 | -1.94737E-17 |
| 24 | 2.7068788E-10 | -3.536863E-12 | -3.5392498E-12 | 1.6804859E-13 | 2.5765486E-14 | -1.7423017E-15 | -9.8736729E-17 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 23 | -2.0411231E-18 | 8.7644939E-20 | -3.3578339E-22 |
| 24 | 8.0263862E-18 | 1.5551676E-19 | -1.42444E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.032 | mm | 0.128 | printed | TABLE-US-00035 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
