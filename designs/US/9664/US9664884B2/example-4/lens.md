# Wide-angle lens, 17 elements, 10 mm, f/1.9

- lens: US9664884B2/example-4
- source: US9664884B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 1.9
- half_field_deg: 54.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 17 elements and 6 aspheric surfaces. The focal length is 10 mm at f/1.9,
with a half field of 54.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.473 | 6.91 | 1.491 / 57.56 | element 1, asphere |
| 2 | -364.124 | 0.99 | air | asphere |
| 3 | 90.99 | 5.76 | 1.491 / 57.56 | element 2, asphere |
| 4 | 97.838 | 16.19 | air | asphere |
| 5 | 1006.495 | 2.62 | 1.79952 / 42.22 | element 3 |
| 6 | 28.321 | 26.08 | air |  |
| 7 | -85.2 | 2.62 | 1.60311 / 60.64 | element 4 |
| 8 | 98.071 | 7.85 | air |  |
| 9 | -160.085 | 2.1 | 1.58913 / 61.14 | element 5 |
| 10 | 56.118 | 9.76 | 1.51823 / 58.9 | element 6 |
| 11 | -130.056 | 16.85 | air |  |
| 12 | 90.048 | 8.38 | 1.804 / 46.58 | element 7 |
| 13 | -111.405 | 15.69 | air |  |
| 14 | 88.551 | 5.24 | 1.64769 / 33.79 | element 8 |
| 15 | -3657.977 | 3.12 | air |  |
| 16 | -74.58 | 1.57 | 1.72 / 41.98 | element 9 |
| 17 | -484.105 | 22.29 | air |  |
| 18 | 53.058 | 4.72 | 1.497 / 81.54 | element 10 |
| 19 | -578.207 | 10.86 | air |  |
| 20 | 64.603 | 2.14 | 1.80139 / 45.45 | element 11, asphere |
| 21 | 25.779 | 2.04 | air | asphere |
| 22 | 38.791 | 9.98 | 1.497 / 81.54 | element 12 |
| 23 | -15.962 | 2.1 | 1.804 / 46.58 | element 13 |
| 24 | -73.07 | 1.05 | air |  |
| 25 | -77.08 | 2.63 | 1.8061 / 40.92 | element 14 |
| 26 | 42.638 | 6.64 | 1.497 / 81.54 | element 15 |
| 27 | -52.052 | 0.45 | air |  |
| 28 | 98.893 | 8.38 | 1.497 / 81.54 | element 16 |
| 29 | -32.873 | 0.31 | air |  |
| 30 | 102.241 | 6.28 | 1.58913 / 61.14 | element 17 |
| 31 | -85.197 | 10.63 | air |  |
| 32 | infinity | 36.66 | 1.51633 / 64.14 |  |
| 33 | infinity | -0.001452 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.5788085 | -3.7908092E-17 | 1.3385121E-05 | 2.0294438E-06 | -2.2821554E-07 | 1.0203636E-08 | -2.5051835E-10 | 3.1507954E-12 |
| 2 | 37.241651 | 7.8715209E-18 | 1.1690013E-05 | 1.625275E-06 | -1.0799891E-07 | 1.762733E-09 | -2.4591751E-11 | 2.0697909E-12 |
| 3 | 1.9403772 | 9.2608239E-20 | 9.5503406E-06 | 1.0586224E-06 | -8.6400372E-08 | -1.3746911E-09 | 1.901735E-10 | -3.156969E-13 |
| 4 | -10.0358134 | -7.9983849E-20 | 1.7703753E-05 | 8.4788108E-07 | -1.2464529E-07 | -2.0240557E-09 | 4.4101474E-10 | -1.9502578E-12 |
| 20 | 0 | 0 | -2.5808895E-06 | 0 | -4.7626487E-09 | 0 | 1.5241956E-10 | 0 |
| 21 | 0 | 0 | -5.7597999E-06 | 0 | -2.0538315E-08 | 0 | 1.3897772E-10 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 3.5181873E-16 | -7.3306154E-16 | 1.3337439E-17 | -1.2674202E-19 | 6.6761992E-22 | -2.1608122E-25 | -2.9702118E-26 |
| 2 | -5.5264322E-14 | -7.4042037E-17 | 1.8845627E-17 | -9.1310019E-20 | -3.59936E-21 | 2.9973181E-23 | 3.1362766E-25 |
| 3 | -1.9497158E-13 | 1.8895695E-15 | 1.0417912E-16 | -1.5142925E-18 | -2.8128666E-20 | 5.0399618E-22 | 3.0368009E-24 |
| 4 | -7.1333088E-13 | 1.0333916E-14 | 5.8608071E-16 | -1.1864215E-17 | -2.3957875E-19 | 5.6996486E-21 | 3.8746625E-23 |
| 20 | -3.0007334E-14 | 0 | -5.9587736E-16 | 0 | -1.1314014E-21 | 0 | 5.1335295E-25 |
| 21 | 2.5449333E-14 | 0 | -8.5087601E-16 | 0 | -1.3464629E-18 | 0 | 3.685643E-26 |

| surface | A17 | A18 |
|---|---|---|
| 1 | 1.8148001E-28 | 0 |
| 2 | -3.3946983E-27 | 0 |
| 3 | -6.2144585E-26 | 0 |
| 4 | -1.0099483E-24 | 0 |
| 20 | 0 | 1.9543992E-30 |
| 21 | 0 | -5.3037352E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
