# Camera lens, 8 elements, 36.431 mm, f/2.06

- lens: US9671594B2/example-2
- source: US9671594B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.431
- f_number: 2.06
- half_field_deg: 22.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 36.431 mm at f/2.06, with a half field of 22.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.85025 | 2.5 | 1.816 / 46.62 | element 1 |
| 2 | 211.65751 | 0.2 | air |  |
| 3 | 27.76456 | 4.01 | 1.816 / 46.62 | element 2 |
| 4 | -231.53413 | 0.95 | 1.95906 / 17.47 | element 3 |
| 5 | 123.04063 | 2.767 | air |  |
| 6 | -596.5227 | 0.786 | 1.59282 / 68.62 | element 4 |
| 7 | 19.0738 | 8.28 | air |  |
| 8 | infinity | 5.038 | air | stop |
| 9 | -78.78514 | 3.5 | 1.854 / 40.39 | element 5, asphere |
| 10 | -13.91031 | 0.386 | air | asphere |
| 11 | -11.36364 | 1.06 | 1.64769 / 33.79 | element 6 |
| 12 | 16.66668 | 7.75 | 1.788 / 47.37 | element 7 |
| 13 | -19.04685 | 5.517 | air |  |
| 14 | -26.03384 | 1.875 | 1.51633 / 64.06 | element 8, asphere |
| 15 | -249.98924 | 9.519 | air | asphere |
| 16 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.816 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | -1.04748686 | 3.5253233E-20 | 4.6724953E-06 | -9.4579745E-05 | 4.5349592E-05 | -3.554132E-06 | -3.5528516E-06 | 7.0832055E-07 |
| 10 | -0.54007933 | 1.5648004E-19 | -4.4284786E-05 | -2.8925792E-05 | 6.6823059E-06 | 3.2422831E-06 | -1.8905913E-06 | 8.5372997E-08 |
| 14 | -2.6703883 | -1.7347235E-19 | -1.3291234E-04 | 4.0047196E-05 | -7.8968569E-07 | -6.3846508E-06 | 1.4853489E-06 | 1.0992716E-07 |
| 15 | 9.635854 | 2.9970387E-19 | -2.250798E-04 | 2.0762828E-04 | -7.2302374E-05 | 6.059628E-06 | 1.8663432E-06 | -3.68872E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 9 | 1.6911617E-07 | -5.2776138E-08 | -3.6698698E-09 | 2.1140606E-09 | -2.5006965E-11 | -4.4048952E-11 | 2.5043998E-12 |
| 10 | 1.1070417E-07 | -1.6389017E-08 | -2.8771602E-09 | 7.0680329E-10 | 2.5850819E-11 | -1.4431725E-11 | 2.755835E-13 |
| 14 | -6.8627656E-08 | 2.7332909E-09 | 1.3275343E-09 | -1.230933E-10 | -1.185272E-11 | 1.7878821E-12 | 2.9403651E-14 |
| 15 | -1.7168511E-08 | 7.9319785E-09 | -8.498011E-11 | -9.3022625E-11 | 3.423052E-12 | 6.3384205E-13 | -3.2651552E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 9 | 4.2447155E-13 | -3.6239901E-14 | -1.3083724E-15 | 1.4275599E-16 |
| 10 | 1.4262703E-13 | -6.8629882E-15 | -5.4848465E-16 | 3.5772464E-17 |
| 14 | -1.1870394E-14 | 2.2139943E-16 | 3.0478916E-17 | -1.1724516E-18 |
| 15 | -2.3966426E-15 | 1.455534E-16 | 3.9452245E-18 | -2.6367377E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.431 | mm | 0.146 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
