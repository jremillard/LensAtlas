# Camera lens, 14 elements, 16.49 mm, f/1.44

- lens: US10018811B2/example-3
- source: US10018811B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.49
- f_number: 1.44
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements and 4 aspheric surfaces. The focal length is 16.49 mm at f/1.44, with a half field of
41.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.706 | 1.8 | 1.92119 / 23.96 | element 1 |
| 2 | 18.2532 | 5.0246 | air |  |
| 3 | 57.8162 | 1.8 | 1.58313 / 59.46 | element 2, asphere |
| 4 | 23.5856 | 9.6817 | air | asphere |
| 5 | -38.8477 | 1.4 | 1.48749 / 70.24 | element 3 |
| 6 | 43.9721 | 0.9985 | air |  |
| 7 | 67.8014 | 5.1548 | 2.001 / 29.13 | element 4 |
| 8 | -58.5261 | 1.41 | 1.51742 / 52.43 | element 5 |
| 9 | -153.8933 | 0.13 | air |  |
| 10 | 29.2976 | 4.5967 | 1.883 / 40.76 | element 6 |
| 11 | 222.3909 | 5.84 | air |  |
| 12 | 23.5355 | 4.0344 | 1.816 / 46.62 | element 7 |
| 13 | 149.2031 | 0.236 | air |  |
| 14 | 38.579 | 1.1 | 1.95906 / 17.47 | element 8 |
| 15 | 16.4746 | 4.0674 | air |  |
| 16 | infinity | 3.3737 | air | stop |
| 17 | -13.9726 | 1.7576 | 1.80348 / 40.45 | element 9, asphere |
| 18 | -14.9863 | 2.2429 | air | asphere |
| 19 | -25.1188 | 3.7585 | 1.59282 / 68.62 | element 10 |
| 20 | -11.3526 | 1.4 | 1.74077 / 27.79 | element 11 |
| 21 | -16.9261 | 0.13 | air |  |
| 22 | 1099.872 | 6.5721 | 1.497 / 81.61 | element 12 |
| 23 | -17.3475 | 1 | air |  |
| 24 | 108.436 | 2.0807 | 2.001 / 29.13 | element 13 |
| 25 | -388.4758 | 2.2204 | air |  |
| 26 | -166.417 | 1.3 | 1.89286 / 20.36 | element 14 |
| 27 | 66.6777 | 9 | air |  |
| 28 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 29 | infinity | 3.0594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.79779601 | -6.9846558E-04 | 3.403618E-04 | -1.3392073E-05 | -5.8868271E-06 | 1.2130161E-06 | -9.3936076E-08 | 1.2480526E-09 |
| 4 | -0.10849889 | -8.1859783E-04 | 4.4005324E-04 | -4.8704908E-05 | 1.3018176E-06 | 3.0851783E-07 | -2.615712E-08 | 2.4283132E-10 |
| 17 | 0.3581104 | 4.389467E-04 | -5.7402915E-04 | 3.6494293E-04 | -8.2832464E-05 | -3.0924457E-06 | 4.8360213E-06 | -5.7443079E-07 |
| 18 | -0.36573085 | 3.6347751E-04 | -3.0935766E-04 | 1.8342083E-04 | -2.4359825E-05 | -5.333599E-06 | 1.4890562E-06 | 1.7669336E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 1.0396989E-10 | 1.4353139E-11 | -1.0046307E-12 | -6.0946865E-14 | 1.8634284E-15 | 2.584225E-16 | 7.9035821E-18 |
| 4 | -3.6785191E-10 | 5.0871939E-11 | 1.6908288E-12 | -3.968818E-13 | -1.3058809E-14 | 2.8316972E-15 | -2.9702522E-17 |
| 17 | 8.0609399E-09 | -2.70615E-08 | 9.4869944E-09 | -8.7093274E-10 | -7.3028269E-11 | 2.4855664E-11 | -2.8611845E-12 |
| 18 | -5.2670895E-08 | -4.6955782E-09 | 7.624444E-10 | 2.0133476E-10 | -9.7343986E-12 | -4.7419106E-12 | 1.100241E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -1.3972849E-18 | -2.0929379E-20 | 4.2639808E-21 | -9.1345334E-23 |
| 4 | -3.2494268E-18 | -3.1467823E-19 | 2.9515492E-20 | -5.9737889E-22 |
| 17 | 1.4608615E-13 | 7.7704286E-15 | -1.5322749E-15 | 6.0389158E-17 |
| 18 | 6.4152069E-14 | -6.9568059E-16 | -6.3822337E-16 | 3.2414456E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.49 | mm | 0.066 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
