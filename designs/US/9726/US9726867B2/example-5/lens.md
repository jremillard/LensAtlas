# Wide-angle lens, 10 elements, 4.09 mm, f/1.6

- lens: US9726867B2/example-5
- source: US9726867B2
- example: Example 5, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.09
- f_number: 1.6
- half_field_deg: 62.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 4 aspheric surfaces. The focal length is 4.09 mm at
f/1.6, with a half field of 62.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.7699 | 1.3146 | 1.71299 / 53.87 | element 1 |
| 2 | 12.1207 | 5.8219 | air |  |
| 3 | 65.5408 | 1.1307 | 1.62041 / 60.29 | element 2 |
| 4 | 11.8566 | 8.378 | air |  |
| 5 | -62.2035 | 3.5325 | 1.59522 / 67.74 | element 3 |
| 6 | 14.2879 | 4.344 | 1.7495 / 35.28 | element 4 |
| 7 | -34.39 | 0.2916 | air |  |
| 8 | -22.3051 | 1.0847 | 1.717 / 47.92 | element 5, asphere |
| 9 | -293.9954 | 14.7989 | air | asphere |
| 10 | infinity | 8.4649 | air | stop |
| 11 | 13.1546 | 3.3051 | 1.497 / 81.61 | element 6, asphere |
| 12 | -96.4129 | 0.7237 | air | asphere |
| 13 | 300.4382 | 0.71 | 1.48749 / 70.23 | element 7 |
| 14 | 8.9984 | 5.6574 | 1.497 / 81.54 | element 8 |
| 15 | -14.9174 | 0.1498 | air |  |
| 16 | 26.69 | 0.9931 | 1.801 / 34.97 | element 9 |
| 17 | 7.774 | 4.2079 | 1.497 / 81.54 | element 10 |
| 18 | -82.4609 | 7.1084 | air |  |
| 19 | infinity | 1 | 1.51633 / 64.14 |  |
| 20 | infinity | 5.4125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 8 | -1.36777651 | 1.094241E-04 | -1.9063239E-05 | 6.8187844E-07 | 6.2129908E-07 | -9.2366784E-08 | -2.9226259E-09 | 6.9715323E-10 |
| 9 | 3.6198668 | 1.2179437E-04 | -2.6473859E-05 | 3.4330657E-06 | 1.6002858E-07 | -7.2804966E-08 | 1.5322403E-09 | 2.0178266E-10 |
| 11 | 0.4897634 | -7.3730815E-05 | -3.718632E-05 | 1.1311053E-05 | -1.9469049E-06 | 1.2331748E-07 | -2.2801119E-09 | -5.7214951E-10 |
| 12 | -18.500925 | 1.5411423E-04 | -3.8875354E-05 | 1.0504451E-05 | -1.1725287E-06 | -1.7561052E-08 | 4.6579345E-09 | -2.4510441E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.09 | mm | 0.0164 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
