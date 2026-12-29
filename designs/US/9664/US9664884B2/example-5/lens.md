# Wide-angle lens, 17 elements, 10 mm, f/1.9

- lens: US9664884B2/example-5
- source: US9664884B2
- example: Example 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 1.9
- half_field_deg: 53.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 17 elements and 6 aspheric surfaces. The focal length is 10 mm at f/1.9,
with a half field of 53.9 degrees.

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
- Half field: 53.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -49.306 | 6.88 | 1.491 / 57.56 | element 1, asphere |
| 2 | -377.175 | 0.31 | air | asphere |
| 3 | 93.173 | 5.73 | 1.491 / 57.56 | element 2, asphere |
| 4 | 97.503 | 15.35 | air | asphere |
| 5 | 758.882 | 2.6 | 1.8061 / 40.92 | element 3 |
| 6 | 28.573 | 25.07 | air |  |
| 7 | -89.139 | 3.21 | 1.60311 / 60.64 | element 4 |
| 8 | 98.177 | 7.32 | air |  |
| 9 | -148.344 | 2.39 | 1.58913 / 61.14 | element 5 |
| 10 | 53.418 | 9.72 | 1.51742 / 52.43 | element 6 |
| 11 | -128.522 | 16.52 | air |  |
| 12 | 89.485 | 8.91 | 1.804 / 46.58 | element 7 |
| 13 | -110.313 | 15.42 | air |  |
| 14 | 85.877 | 5.23 | 1.6398 / 34.46 | element 8 |
| 15 | 20531.581 | 3.3 | air |  |
| 16 | -74.032 | 1.99 | 1.72 / 41.98 | element 9 |
| 17 | -591.012 | 21.19 | air |  |
| 18 | 49.297 | 4.75 | 1.497 / 81.54 | element 10 |
| 19 | -652.466 | 11.27 | air |  |
| 20 | 64.553 | 1.89 | 1.80139 / 45.45 | element 11, asphere |
| 21 | 25.503 | 1.58 | air | asphere |
| 22 | 39.317 | 11.37 | 1.497 / 81.54 | element 12 |
| 23 | -15.637 | 2.08 | 1.804 / 46.58 | element 13 |
| 24 | -76.937 | 1.04 | air |  |
| 25 | -83.901 | 2.61 | 1.8061 / 40.92 | element 14 |
| 26 | 42.557 | 6.32 | 1.497 / 81.54 | element 15 |
| 27 | -52.884 | 0.31 | air |  |
| 28 | 98.544 | 8.7 | 1.497 / 81.54 | element 16 |
| 29 | -32.31 | 0.35 | air |  |
| 30 | 99.851 | 6.25 | 1.58913 / 61.14 | element 17 |
| 31 | -81.455 | 10.57 | air |  |
| 32 | infinity | 36.46 | 1.51633 / 64.14 |  |
| 33 | infinity | 0.002473 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.4711432 | 2.5764711E-18 | 1.6092867E-05 | 1.8633803E-06 | -2.2858461E-07 | 1.0314678E-08 | -2.4756844E-10 | 2.9714934E-12 |
| 2 | 37.187655 | 1.4000753E-17 | 1.4739662E-05 | 1.6999016E-06 | -1.0877226E-07 | 7.8975403E-10 | 1.3170157E-11 | 1.9756114E-12 |
| 3 | 2.0605228 | 0 | 9.3509256E-06 | 9.6450533E-07 | -8.8982689E-08 | -1.2177178E-09 | 1.943224E-10 | -2.8258722E-13 |
| 4 | -10.9561112 | -1.5485667E-19 | 1.8812117E-05 | 5.6933513E-07 | -1.404092E-07 | -1.2034138E-10 | 4.6362327E-10 | -6.4651273E-12 |
| 20 | 0 | 0 | -2.6293345E-06 | 0 | -4.9793148E-09 | 0 | 1.5876122E-10 | 0 |
| 21 | 0 | 0 | -5.8321203E-06 | 0 | -2.107877E-08 | 0 | 1.4399104E-10 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 7.228882E-16 | -6.6504659E-16 | 1.2946853E-17 | -1.3945295E-19 | 7.0543715E-22 | 1.7276031E-24 | -3.2715219E-26 |
| 2 | -6.5456182E-14 | -1.5050964E-16 | 2.3232216E-17 | -7.5436428E-20 | -4.4377295E-21 | 2.872778E-23 | 3.6201454E-25 |
| 3 | -1.9657534E-13 | 1.6622432E-15 | 1.0352206E-16 | -1.3247801E-18 | -2.7532322E-20 | 4.3866477E-22 | 2.926343E-24 |
| 4 | -7.0571657E-13 | 1.5897365E-14 | 5.5252166E-16 | -1.5574958E-17 | -2.1744443E-19 | 6.9511255E-21 | 3.4115455E-23 |
| 20 | -3.1579186E-14 | 0 | -6.2988774E-16 | 0 | 3.5257466E-20 | 0 | 5.5636747E-25 |
| 21 | 2.669853E-14 | 0 | -9.0001074E-16 | 0 | -1.5440358E-18 | 0 | 3.8230243E-26 |

| surface | A17 | A18 |
|---|---|---|
| 1 | 6.3199645E-29 | 0 |
| 2 | -3.1738127E-27 | 0 |
| 3 | -5.3818255E-26 | 0 |
| 4 | -1.1750605E-24 | 0 |
| 20 | 0 | 2.1410084E-30 |
| 21 | 0 | -5.8101444E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
