# Wide-angle lens, 10 elements, 4.16 mm, f/1.6

- lens: US9726867B2/example-4
- source: US9726867B2
- example: Example 4, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.16
- f_number: 1.6
- half_field_deg: 63.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 4 aspheric surfaces. The focal length is 4.16 mm at
f/1.6, with a half field of 63.3 degrees.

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
- Half field: 63.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.7869 | 1.1998 | 1.58313 / 59.38 | element 1 |
| 2 | 12.4808 | 6.4967 | air |  |
| 3 | 403.31 | 1.1042 | 1.62041 / 60.29 | element 2 |
| 4 | 12.2516 | 8.1915 | air |  |
| 5 | -54.9632 | 3.2327 | 1.59522 / 67.74 | element 3 |
| 6 | 14.5682 | 4.1983 | 1.7495 / 35.28 | element 4 |
| 7 | -33.296 | 0.2999 | air |  |
| 8 | -23.9469 | 0.8 | 1.717 / 47.92 | element 5, asphere |
| 9 | -349.0909 | 14.63 | air | asphere |
| 10 | infinity | 8.4727 | air | stop |
| 11 | 12.8129 | 3.3474 | 1.497 / 81.61 | element 6, asphere |
| 12 | -102.2554 | 0.7274 | air | asphere |
| 13 | 256.7987 | 0.7102 | 1.48749 / 70.23 | element 7 |
| 14 | 8.9999 | 5.5462 | 1.497 / 81.54 | element 8 |
| 15 | -15.4159 | 0.2194 | air |  |
| 16 | 24.9887 | 0.8334 | 1.801 / 34.97 | element 9 |
| 17 | 7.5482 | 4.2582 | 1.497 / 81.54 | element 10 |
| 18 | -93.3786 | 7.1084 | air |  |
| 19 | infinity | 1 | 1.51633 / 64.14 |  |
| 20 | infinity | 5.3346 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0.6108197 | 1.4270929E-05 | -2.7900525E-06 | -1.5553082E-07 | 1.1794428E-07 | -4.7051041E-09 | -1.2658749E-09 | 8.5040811E-11 |
| 9 | 3.5489876 | 7.1190181E-06 | -2.5973947E-06 | -1.938961E-07 | 1.0841423E-07 | -1.4409977E-09 | -1.2427174E-09 | 5.1002719E-11 |
| 11 | 0.4904083 | -5.324666E-05 | -4.8042049E-05 | 1.1995285E-05 | -1.753133E-06 | 9.9307511E-08 | -1.7491619E-09 | -6.0392098E-10 |
| 12 | -21.203289 | 1.8317645E-04 | -5.6955866E-05 | 1.3086312E-05 | -1.1509988E-06 | -4.7496322E-08 | 6.6934664E-09 | -3.1180552E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.16 | mm | 0.0166 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
