# Camera lens, 16 elements, 32.299 mm, f/1.03

- lens: US11841486B2/example-17
- source: US11841486B2
- example: Example 17, TABLE-US-00062 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.299
- f_number: 1.03
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
16 elements and 2 aspheric surfaces. The focal length is 32.299 mm at f/1.03, with a half field of
24.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -336.27458 | 2.2 | 1.48749 / 70.24 | element 1 |
| 2 | 38.98761 | 15.631 | air |  |
| 3 | -46.53554 | 2.21 | 1.59551 / 39.24 | element 2 |
| 4 | 249.77972 | 5.766 | 1.883 / 39.22 | element 3 |
| 5 | -160.59902 | 0.8 | air |  |
| 6 | 276.62948 | 8.35 | 2.00069 / 25.46 | element 4 |
| 7 | -81.3689 | 3.916 | air |  |
| 8 | -63.06549 | 2.21 | 1.69895 / 30.13 | element 5 |
| 9 | 135.70322 | 3.841 | 1.883 / 39.22 | element 6 |
| 10 | 422.33573 | 1.5 | air |  |
| 11 | 102.34565 | 15.415 | 1.43875 / 94.66 | element 7 |
| 12 | -44.71698 | 2.2 | 1.85896 / 22.73 | element 8 |
| 13 | -77.19256 | 0.1 | air |  |
| 14 | 101.83391 | 9.311 | 1.59282 / 68.62 | element 9 |
| 15 | -119.76934 | 5.583 | air |  |
| 16 | 69.07462 | 5.899 | 1.95906 / 17.47 | element 10 |
| 17 | 449.86569 | 0.6 | air |  |
| 18 | 33.09295 | 10.662 | 1.59282 / 68.62 | element 11 |
| 19 | -150.72672 | 1.7 | 1.85896 / 22.73 | element 12 |
| 20 | 26.86774 | 6.577 | air |  |
| 21 | infinity | 8.31 | air | stop |
| 22 | -28.9291 | 1.8 | 1.68948 / 31.02 | element 13, asphere |
| 23 | 419.1525 | 1.784 | air | asphere |
| 24 | 124.99078 | 6.834 | 1.883 / 39.22 | element 14 |
| 25 | -19.93892 | 1.22 | 1.5927 / 35.31 | element 15 |
| 26 | 40.55156 | 6.493 | 1.8707 / 40.73 | element 16 |
| 27 | -53.64933 | 14.463 | air |  |
| 28 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 22 | 0 | 3.5406543E-05 | 7.0264041E-06 | -1.1816569E-06 | -2.2756224E-07 | 3.4450831E-08 | 5.4529188E-09 | -8.2702494E-10 |
| 23 | 0 | 4.9366505E-05 | 7.9379491E-06 | -1.4343119E-06 | -2.0060437E-07 | 4.3102131E-08 | 3.4605387E-09 | -9.3263727E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 22 | -8.7833902E-11 | 1.3514381E-11 | 8.989023E-13 | -1.4076774E-13 | -5.5890568E-15 | 8.9135105E-16 | 1.9220049E-17 |
| 23 | -3.7283303E-11 | 1.3092859E-11 | 2.4405774E-13 | -1.1755255E-13 | -9.1931741E-16 | 6.5486383E-16 | 1.7211209E-18 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 22 | -3.1226127E-18 | -2.7989666E-20 | 4.6368363E-21 |
| 23 | -2.06733E-18 | -1.0111723E-21 | 2.830592E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.299 | mm | 0.129 | printed | TABLE-US-00062 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
