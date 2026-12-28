# Camera lens, 17 elements, 32.031 mm, f/1.04

- lens: US12287457B2/example-4
- source: US12287457B2
- example: Example 4, TABLE-US-00013 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.031
- f_number: 1.04
- half_field_deg: 24.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
17 elements and 2 aspheric surfaces. The focal length is 32.031 mm at f/1.04, with a half field of
24.8 degrees.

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
- Half field: 24.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -170.42205 | 2 | 1.95906 / 17.47 | element 1 |
| 2 | 50.93126 | 10 | air |  |
| 3 | -62.89963 | 1.86 | 1.738 / 32.33 | element 2 |
| 4 | 63.23471 | 12.479 | 2.00069 / 25.46 | element 3 |
| 5 | -85.62329 | 0.1 | air |  |
| 6 | 98.56677 | 8 | 1.95906 / 17.47 | element 4 |
| 7 | -121.79029 | 0.477 | air |  |
| 8 | -118.43196 | 1.6 | 1.80518 / 25.42 | element 5 |
| 9 | 80.6537 | 1.155 | air |  |
| 10 | 111.3953 | 10.914 | 1.6516 / 58.55 | element 6 |
| 11 | -53.88195 | 2 | 1.69895 / 30.13 | element 7 |
| 12 | -187.46939 | 0.1 | air |  |
| 13 | 77.0949 | 5.219 | 1.6968 / 55.53 | element 8 |
| 14 | 430.48603 | 0.01 | air |  |
| 15 | 45.95146 | 4.706 | 1.7725 / 49.6 | element 9 |
| 16 | 76.46363 | 0.25 | air |  |
| 17 | 32.61413 | 11.699 | 1.816 / 46.62 | element 10 |
| 18 | -148.26374 | 1.01 | 1.69895 / 30.13 | element 11 |
| 19 | 58.93531 | 0.528 | air |  |
| 20 | 72.9341 | 1.3 | 1.8 / 29.84 | element 12 |
| 21 | 20.09516 | 7 | air |  |
| 22 | infinity | 8.784 | air | stop |
| 23 | -15.1579 | 1.7 | 1.8061 / 40.73 | element 13, asphere |
| 24 | -20.92915 | 0.1 | air | asphere |
| 25 | 98.17592 | 7.4 | 1.816 / 46.62 | element 14 |
| 26 | -20.50642 | 1.22 | 1.78472 / 25.68 | element 15 |
| 27 | 51.14074 | 7.6 | 1.883 / 39.22 | element 16 |
| 28 | -29.09669 | 1.5 | air |  |
| 29 | -96.04384 | 1.3 | 1.89286 / 20.36 | element 17 |
| 30 | -204.55708 | 11 | air |  |
| 31 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 32 | infinity | 1.31 | air |  |
| 33 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 34 | infinity | 1.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 23 | 0 | 1.3211887E-04 | 1.1634328E-05 | -2.9087313E-06 | 2.2227009E-07 | 2.0727705E-08 | -3.2564526E-09 | -4.7536117E-11 |
| 24 | 0 | 1.2050752E-04 | 1.1221955E-05 | -2.7613273E-06 | 1.465835E-07 | 6.4386926E-08 | -1.0901974E-08 | -6.8694012E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 23 | -2.5124386E-11 | 5.5141964E-12 | 5.8876373E-13 | -1.1569406E-13 | -1.3487895E-15 | 8.4031933E-16 | -1.94737E-17 |
| 24 | 2.7059934E-10 | -3.5423643E-12 | -3.539661E-12 | 1.6811758E-13 | 2.577029E-14 | -1.7421479E-15 | -9.8711547E-17 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 23 | -2.0411231E-18 | 8.7644939E-20 | -3.519495E-22 |
| 24 | 8.0324338E-18 | 1.5542646E-19 | -1.4295009E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.031 | mm | 0.128 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
