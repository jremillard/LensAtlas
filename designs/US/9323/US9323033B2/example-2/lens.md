# Camera lens, 19 elements, 1 mm, f/1.66

- lens: US9323033B2/example-2
- source: US9323033B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.66
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 19
elements and 4 aspheric surfaces. The focal length is 1 mm at f/1.66, with a half field of 36.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.8439 | 0.52 | 1.80518 / 25.42 | element 1 |
| 2 | 13.9638 | 2.4 | 1.497 / 81.54 | element 2 |
| 3 | -61.9007 | 0.02 | air |  |
| 4 | 23.1316 | 1.01 | 1.497 / 81.54 | element 3 |
| 5 | 238.1287 | 0.02 | air |  |
| 6 | 10.1021 | 1.1 | 1.804 / 46.58 | element 4 |
| 7 | 27.3592 | 0.21 | air |  |
| 8 | 14.2796 | 0.19 | 1.883 / 40.76 | element 5 |
| 9 | 1.8911 | 1.02 | air |  |
| 10 | -7.1447 | 0.17 | 1.883 / 40.76 | element 6 |
| 11 | 6.8241 | 0.02 | air |  |
| 12 | 3.8768 | 0.98 | 1.84661 / 23.78 | element 7 |
| 13 | -5.2151 | 0.18 | 1.83481 / 42.73 | element 8 |
| 14 | 126.2615 | 10.09 | air |  |
| 15 | infinity | 0.47 | air | stop |
| 16 | 38.2624 | 0.77 | 1.58313 / 59.46 | element 9, asphere |
| 17 | -6.1929 | 0.21 | air | asphere |
| 18 | -3.6458 | 0.2 | 1.84501 / 43.5 | element 10 |
| 19 | 4.0435 | 1.1 | 1.81507 / 24.25 | element 11 |
| 20 | -9.6464 | 0.67 | air |  |
| 21 | 6.9272 | 0.21 | 1.83953 / 28.21 | element 12 |
| 22 | 4.0731 | 1.19 | 1.48749 / 57.35 | element 13 |
| 23 | -9.2373 | 0.35 | air |  |
| 24 | -9.8597 | 0.38 | 1.82803 / 45.2 | element 14 |
| 25 | -35.8381 | 2.1 | air |  |
| 26 | 9.2622 | 1.2 | 1.51995 / 63.32 | element 15 |
| 27 | -4.1315 | 0.22 | 1.845 / 22.75 | element 16 |
| 28 | -13.7909 | 0.12 | air |  |
| 29 | 10.6566 | 1.23 | 1.58313 / 59.46 | element 17, asphere |
| 30 | -5.1097 | 0.36 | air | asphere |
| 31 | -5.642 | 0.23 | 1.77929 / 50.07 | element 18 |
| 32 | 4.3801 | 1.75 | 1.70843 / 45.51 | element 19 |
| 33 | -5.1076 | 2.39 | air |  |
| 34 | infinity | 4.92 | 1.70155 / 41.1 |  |
| 35 | infinity | 1.58 | 1.51632 / 64 |  |
| 36 | infinity | 0.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 16 | -15.676615 | -5.2503283E-07 | 6.154233E-03 | -8.0261417E-04 | 2.2116537E-04 | -4.8862624E-04 | 5.2682716E-04 | -7.5122916E-05 |
| 17 | -7.8500601 | -2.6469422E-06 | -1.7630703E-03 | 1.6068166E-03 | -2.732193E-03 | -6.2340824E-04 | 3.7675774E-03 | -3.0053018E-03 |
| 29 | -5.1096673 | -1.3586751E-06 | -6.2285514E-04 | 1.688619E-03 | -1.2765292E-03 | -4.4168116E-05 | 5.0714647E-04 | -1.9029311E-04 |
| 30 | -2.2464168 | -4.2777417E-08 | 4.2553668E-04 | -1.1361229E-04 | 7.0181691E-06 | -6.6585644E-06 | 7.5228212E-06 | -3.4834405E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 16 | -5.1876742E-04 | 6.5066864E-04 | -3.1267727E-04 | -4.6003609E-06 | 7.2993883E-05 | -3.0667549E-05 | 4.2741351E-06 |
| 17 | 8.1473667E-04 | -6.9008165E-05 | 3.7617472E-04 | -5.5552025E-04 | 3.5033607E-04 | -1.0791384E-04 | 1.33169E-05 |
| 29 | -3.4802139E-05 | 2.9391313E-05 | 5.4835971E-06 | -9.385176E-06 | 3.7730191E-06 | -7.4364433E-07 | 6.0829704E-08 |
| 30 | 3.9843175E-07 | 2.3075048E-07 | 1.167348E-07 | -2.2052445E-07 | 1.0432887E-07 | -2.2316108E-08 | 1.8752975E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
