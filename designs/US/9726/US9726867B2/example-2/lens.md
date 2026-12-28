# Wide-angle lens, 10 elements, 4.14 mm, f/1.61

- lens: US9726867B2/example-2
- source: US9726867B2
- example: Example 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.14
- f_number: 1.61
- half_field_deg: 63.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 2 aspheric surfaces. The focal length is 4.14 mm at
f/1.61, with a half field of 63.1 degrees.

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
- Half field: 63.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.7341 | 1.1054 | 1.58313 / 59.38 | element 1 |
| 2 | 13.0911 | 6.1336 | air |  |
| 3 | 110.4658 | 1.1 | 1.63854 / 55.38 | element 2 |
| 4 | 10.8817 | 10.6009 | air |  |
| 5 | -31.0454 | 2.7725 | 1.497 / 81.54 | element 3 |
| 6 | 17.6271 | 2.6615 | 1.69895 / 30.13 | element 4 |
| 7 | 263.9315 | 14.5117 | air |  |
| 8 | infinity | 8.6343 | air | stop |
| 9 | 18.6916 | 1.4475 | 1.58313 / 59.46 | element 5, asphere |
| 10 | 33.872 | 0.2671 | air | asphere |
| 11 | 17.2484 | 4.6397 | 1.497 / 81.54 | element 6 |
| 12 | -17.2484 | 0.1 | air |  |
| 13 | -66.8501 | 0.71 | 1.48749 / 70.23 | element 7 |
| 14 | 8.1704 | 4.7447 | 1.497 / 81.54 | element 8 |
| 15 | -19.1018 | 0.1001 | air |  |
| 16 | 38.6208 | 0.71 | 1.801 / 34.97 | element 9 |
| 17 | 7.2863 | 5 | 1.497 / 81.54 | element 10 |
| 18 | -123.346 | 5 | air |  |
| 19 | infinity | 1 | 1.51633 / 64.14 |  |
| 20 | infinity | 5.6484 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | 1.0020286 | 0 | 4.9313365E-05 | -1.3890819E-05 | -1.696258E-06 | 1.2139815E-06 | -2.4774312E-07 | -1.0428084E-08 |
| 10 | 5.0276367 | 3.1583495E-19 | 2.5757255E-04 | -3.5694604E-05 | 4.470471E-06 | 1.0285347E-06 | -4.2314109E-07 | 1.904526E-08 |

| surface | A10 |
|---|---|
| 9 | 2.8732969E-09 |
| 10 | 1.507889E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.14 | mm | 0.0166 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
