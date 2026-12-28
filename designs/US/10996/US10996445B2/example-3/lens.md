# Camera lens, 12 elements, 34.993 mm, f/2.88

- lens: US10996445B2/example-3
- source: US10996445B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.993
- f_number: 2.88
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements and 6 aspheric surfaces. The focal length is 34.993 mm at f/2.88, with a half field of
40.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.84269 | 2.4 | 1.60311 / 60.64 | element 1 |
| 2 | 24.6343 | 6.08 | air |  |
| 3 | 57.99304 | 2.4 | 1.497 / 81.54 | element 2 |
| 4 | 25.51564 | 2.5 | air |  |
| 5 | 50.41088 | 4.38 | 1.7725 / 49.5 | element 3, asphere |
| 6 | 100.97491 | 6.8 | air | asphere |
| 7 | 34.34135 | 6.75 | 1.62004 / 36.26 | element 4 |
| 8 | 245.59532 | 4.88 | air |  |
| 9 | -562.71389 | 3.16 | 1.83918 / 23.86 | element 5 |
| 10 | 26.98954 | 5.4 | 1.911 / 35.22 | element 6 |
| 11 | -87.05847 | 4.74 | air |  |
| 12 | infinity | 9.3 | air | stop |
| 13 | -17.63481 | 2.41 | 1.5801 / 39.99 | element 7 |
| 14 | 145.72513 | 6 | 1.6124 / 60.68 | element 8 |
| 15 | -23.19562 | 0.3 | air |  |
| 16 | 141.55364 | 8.5 | 1.59743 / 61.25 | element 9, asphere |
| 17 | -39.47489 | 1.89 | air | asphere |
| 18 | -67.07551 | 3.03 | 1.497 / 81.54 | element 10 |
| 19 | -40.2395 | 4.41 | 1.51601 / 77.54 | element 11 |
| 20 | -31.20465 | 4.5 | air |  |
| 21 | -25.56246 | 3.3 | 1.88835 / 35.81 | element 12, asphere |
| 22 | -47.20706 | 25.635 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 1.5532851E-05 | 3.7709937E-07 | -1.6468475E-08 | 5.404637E-10 | 3.4215026E-11 | -1.2682966E-12 | -7.8015884E-14 |
| 6 | 0 | 1.0901524E-05 | 6.9473961E-07 | -3.7465592E-08 | 8.7081108E-10 | -2.1697174E-11 | 1.0152644E-12 | -1.5159066E-13 |
| 16 | 0 | 3.4285205E-06 | -1.8227487E-07 | 8.4872401E-09 | 3.9049988E-09 | -1.4518178E-10 | -7.6786768E-12 | 1.0084892E-12 |
| 17 | 0 | 1.6399576E-05 | -1.5155513E-06 | 1.9009201E-07 | -7.6974405E-09 | -3.1227443E-10 | 5.9389439E-11 | -1.2468E-12 |
| 21 | 0 | -8.0665889E-06 | 0 | -7.1170622E-09 | 0 | -1.1325883E-11 | 0 | 8.0257666E-14 |
| 22 | 0 | -1.0155214E-05 | 0 | -7.790914E-09 | 0 | 1.0274282E-11 | 0 | -2.9389999E-15 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 5 | 6.0538338E-15 | -4.0280349E-16 | 1.4030175E-17 | 3.4734365E-19 | 3.2264423E-20 | 4.1773837E-21 | -1.4213676E-22 |
| 6 | 5.5855065E-15 | 2.5447934E-16 | 1.2722712E-17 | -8.2729445E-19 | 6.2759357E-20 | -7.8801371E-21 | 6.1842121E-22 |
| 16 | 8.5450534E-15 | -1.2689952E-15 | -6.2636154E-17 | -3.0759692E-18 | 9.8269663E-20 | 1.106209E-20 | 1.4913222E-23 |
| 17 | -8.9382169E-14 | 3.0529931E-15 | -2.1546153E-17 | 9.3338545E-18 | 1.1084839E-20 | -1.1347597E-20 | -6.4362752E-22 |
| 21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 5 | -7.6111867E-24 | -5.1414474E-25 | 4.8239498E-26 |
| 6 | 1.459639E-23 | -2.301919E-24 | 6.0854924E-26 |
| 16 | -2.9724289E-24 | 3.1696942E-25 | -3.2929111E-26 |
| 17 | 9.1032485E-25 | -2.9576309E-24 | 1.8498003E-25 |
| 21 | 0 | 0 | 0 |
| 22 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.993 | mm | 0.14 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 25.635 | mm | 0.103 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
