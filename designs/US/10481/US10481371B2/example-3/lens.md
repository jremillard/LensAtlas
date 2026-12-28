# Wide-angle lens, 14 elements, 23.7 mm, f/4.13

- lens: US10481371B2/example-3
- source: US10481371B2
- example: Example 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.7
- f_number: 4.13
- half_field_deg: 50.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 14 elements and 4 aspheric surfaces. The focal length is 23.7 mm at f/4.13, with a half field of
50.8 degrees.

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
- Half field: 50.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.5246 | 1.9976 | 1.70156 / 56.42 | element 1 |
| 2 | 20.3915 | 2.625 | air |  |
| 3 | 33.6472 | 2.0499 | 1.58313 / 59.46 | element 2, asphere |
| 4 | 13.6706 | 14.0026 | air | asphere |
| 5 | -27.8907 | 1.2692 | 1.83513 / 24.33 | element 3 |
| 6 | 22.3409 | 7.3274 | 1.92501 / 35.5 | element 4 |
| 7 | -44.1947 | 3.5369 | air |  |
| 8 | 95.0079 | 3.4796 | 1.516 / 52 | element 5 |
| 9 | 62.2935 | 2.7109 | 1.94275 / 20.01 | element 6 |
| 10 | -89.8872 | 10.5044 | air |  |
| 11 | infinity | 6.9918 | air | stop |
| 12 | 28.2211 | 3.5112 | 1.55103 / 63.04 | element 7 |
| 13 | 108.9573 | 1.2468 | 1.74252 / 27.87 | element 8 |
| 14 | 27.3292 | 0.2088 | air |  |
| 15 | 20.489 | 9.6957 | 1.497 / 81.61 | element 9 |
| 16 | -24.6321 | 2.3528 | air |  |
| 17 | -11.8517 | 1.9959 | 1.85135 / 40.1 | element 10, asphere |
| 18 | -16.4213 | 0.2215 | air | asphere |
| 19 | 9707.5669 | 1.9969 | 2.001 / 29.13 | element 11 |
| 20 | 25.393 | 13.1231 | 1.53775 / 74.7 | element 12 |
| 21 | -51.0287 | 1.9956 | 1.92501 / 18.75 | element 13 |
| 22 | -376.8073 | 0.05 | air |  |
| 23 | 154.1218 | 8.1685 | 1.92501 / 20.47 | element 14 |
| 24 | -57.8417 | 19.6332 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.035961 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.0166841 | 4.7032813E-04 | 1.1030562E-05 | -1.3996398E-06 | 1.1051926E-07 | -2.9695422E-08 | 2.2785834E-09 | 1.1013249E-11 |
| 4 | -1.59415027 | 4.9324641E-04 | 8.6614365E-05 | -1.8514833E-06 | -6.9292864E-08 | 8.7060046E-09 | 2.7558227E-09 | -7.9577185E-10 |
| 17 | -2.4422475 | -6.6603502E-05 | 7.4068969E-06 | 4.1287968E-05 | -1.8148227E-05 | 4.6508626E-06 | -6.0861441E-07 | 8.1395338E-09 |
| 18 | -3.3580472 | -9.0728425E-05 | 1.0575018E-04 | -4.1354411E-06 | 2.1297189E-06 | -5.1330033E-07 | 7.1622727E-08 | -4.2798069E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.0984707E-11 | 4.0978462E-13 | 1.9913131E-14 | 1.7535804E-15 | -4.7963269E-16 | 2.6019479E-17 | -4.5187008E-19 |
| 4 | 6.6805477E-11 | 2.2920102E-12 | -7.4107471E-13 | 2.5994736E-14 | 3.4557508E-15 | -3.13762E-16 | 7.3156192E-18 |
| 17 | 9.509775E-09 | -1.2652257E-09 | 3.1128594E-11 | 7.0949928E-12 | -7.6829295E-13 | 3.1992796E-14 | -5.0905472E-16 |
| 18 | -1.8965541E-10 | 4.8796923E-11 | -4.044462E-12 | 3.6722351E-13 | -3.967676E-14 | 2.530123E-15 | -6.2126073E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.7 | mm | 0.0948 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
