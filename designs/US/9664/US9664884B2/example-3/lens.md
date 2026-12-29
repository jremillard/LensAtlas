# Wide-angle lens, 17 elements, 10 mm, f/1.89

- lens: US9664884B2/example-3
- source: US9664884B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 1.89
- half_field_deg: 52.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 17 elements and 6 aspheric surfaces. The focal length is 10 mm at f/1.89,
with a half field of 52.9 degrees.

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
- Half field: 52.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -49.046 | 6.63 | 1.491 / 57.56 | element 1, asphere |
| 2 | -348.66 | 2.47 | air | asphere |
| 3 | 94.35 | 5.52 | 1.491 / 57.56 | element 2, asphere |
| 4 | 101.667 | 14.36 | air | asphere |
| 5 | 21660.324 | 2.51 | 1.7859 / 44.2 | element 3 |
| 6 | 28.662 | 24.3 | air |  |
| 7 | -84.476 | 2.51 | 1.58913 / 61.14 | element 4 |
| 8 | 74.915 | 12.12 | air |  |
| 9 | 1340.477 | 2.42 | 1.62041 / 60.29 | element 5 |
| 10 | 66.919 | 9.39 | 1.51742 / 52.43 | element 6 |
| 11 | -355.755 | 14.93 | air |  |
| 12 | 94.469 | 8.03 | 1.804 / 46.58 | element 7 |
| 13 | -112.235 | 17.69 | air |  |
| 14 | 93.6 | 5.1 | 1.738 / 32.26 | element 8 |
| 15 | 1310.118 | 4.02 | air |  |
| 16 | -70.197 | 1.51 | 1.72047 / 34.71 | element 9 |
| 17 | -255.671 | 22.02 | air |  |
| 18 | 49.182 | 4.68 | 1.497 / 81.54 | element 10 |
| 19 | -270.234 | 8.95 | air |  |
| 20 | 59.621 | 1.68 | 1.8061 / 40.92 | element 11, asphere |
| 21 | 24.896 | 1.78 | air | asphere |
| 22 | 35.306 | 10.19 | 1.497 / 81.54 | element 12 |
| 23 | -15.826 | 2.01 | 1.804 / 46.58 | element 13 |
| 24 | -80.598 | 1 | air |  |
| 25 | -69.22 | 2.52 | 1.79952 / 42.22 | element 14 |
| 26 | 41.159 | 6.64 | 1.497 / 81.54 | element 15 |
| 27 | -45.031 | 0.3 | air |  |
| 28 | 85.205 | 8.04 | 1.497 / 81.54 | element 16 |
| 29 | -35.537 | 0.3 | air |  |
| 30 | 197.695 | 6.02 | 1.58267 / 46.42 | element 17 |
| 31 | -68.501 | 17.2 | air |  |
| 32 | infinity | 25.11 | 1.51633 / 64.14 |  |
| 33 | infinity | 0.002666 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.1947819 | 7.3342438E-18 | 2.0552582E-05 | 2.499517E-06 | -3.2360418E-07 | 1.5383108E-08 | -3.9287269E-10 | 5.1946552E-12 |
| 2 | 23.261754 | 1.1387367E-17 | 3.5970828E-05 | 2.1886571E-06 | -2.4132488E-07 | 4.6817539E-09 | -1.6907311E-11 | 4.1924161E-12 |
| 3 | 1.3078586 | -5.7977501E-20 | 3.6731751E-05 | 1.461052E-06 | -1.8375089E-07 | -3.1670078E-09 | 3.9590892E-10 | 1.3363423E-12 |
| 4 | -12.665785 | 7.736987E-20 | 2.7351779E-05 | 1.2625028E-06 | -1.5006075E-07 | -6.4215327E-09 | 6.1385799E-10 | 8.3468376E-12 |
| 20 | 0 | 0 | -2.9272496E-06 | 0 | -5.8748817E-09 | 0 | 2.0448032E-10 | 0 |
| 21 | 0 | 0 | -6.5327756E-06 | 0 | -2.5334678E-08 | 0 | 1.8644726E-10 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -2.2290306E-15 | -1.3550123E-15 | 2.8545627E-17 | -2.9055895E-19 | 1.18901E-21 | 3.2824169E-24 | -4.3204888E-26 |
| 2 | -1.7189297E-13 | 2.9592857E-16 | 6.6579111E-17 | -4.5304405E-19 | -1.4438207E-20 | 1.3632477E-22 | 1.4649829E-24 |
| 3 | -4.5044975E-13 | 2.3364064E-15 | 2.8047952E-16 | -2.9693435E-18 | -9.0197905E-20 | 1.2740629E-21 | 1.1710529E-23 |
| 4 | -1.2038421E-12 | 8.7054545E-16 | 1.1977959E-15 | -9.4900026E-18 | -5.9119376E-19 | 6.9503149E-21 | 1.1551196E-22 |
| 20 | -4.3782289E-14 | 0 | -9.4555798E-16 | 0 | -1.9525773E-21 | 0 | 9.6353568E-25 |
| 21 | 3.7131924E-14 | 0 | -1.3501983E-15 | 0 | -2.3237313E-18 | 0 | 6.9177523E-26 |

| surface | A17 | A18 |
|---|---|---|
| 1 | 1.082499E-28 | 0 |
| 2 | -1.6703812E-26 | 0 |
| 3 | -1.936443E-25 | 0 |
| 4 | -1.5959462E-24 | 0 |
| 20 | 0 | 3.9895623E-30 |
| 21 | 0 | -1.0826643E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
