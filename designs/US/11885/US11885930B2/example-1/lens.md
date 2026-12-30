# Miniature camera lens, 3 elements, 2.07 mm, f/1.36

- lens: US11885930B2/example-1
- source: US11885930B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.07
- f_number: 1.36
- half_field_deg: 38.97
- wavelength_um: 0.94
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens assembly and
photographing module". It has 3 elements and 6 aspheric surfaces. The focal length is 2.2 mm at
f/1.36, with a half field of 38.97 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.36 (focal length divided by entrance pupil diameter).
- Half field: 38.97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.005 | air | stop |
| 2 | 3.023 | 0.56 | 1.618 | element 1, asphere |
| 3 | -6.654 | 0.527 | air | asphere |
| 4 | -0.447 | 0.246 | 1.618 | element 2, asphere |
| 5 | -0.836 | 0.03 | air | asphere |
| 6 | 0.959 | 1.158 | 1.618 | element 3, asphere |
| 7 | -14.641 | 0.539 | air | asphere |
| 8 | infinity | 0.21 | 1.508 | filter or cover glass |
| 9 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0065 | 2.9166E-02 | -1.7844E+00 | 1.1548E+01 | -3.9867E+01 | 7.5632E+01 | -7.5805E+01 | 3.1079E+01 |
| 3 | 39.351 | -1.4488E-01 | -2.8782E-01 | 1.4292E+00 | -3.6965E+00 | 4.3074E+00 | -2.3236E+00 | 5.0901E-01 |
| 4 | -2.7047 | -4.2205E-01 | -2.2668E+00 | 1.2148E+01 | -2.4604E+01 | 2.5577E+01 | -1.2949E+01 | 2.4123E+00 |
| 5 | -0.87547 | 1.2705E-01 | -1.0585E+00 | 3.9231E+00 | -6.0785E+00 | 5.0459E+00 | -2.1664E+00 | 3.695E-01 |
| 6 | -9.8976 | 1.0006E-01 | -9.3173E-02 | 1.3504E-01 | -1.287E-01 | 6.0469E-02 | -1.1509E-02 | 0 |
| 7 | -76.635 | 3.827E-02 | -3.984E-02 | 7.7215E-02 | -5.5936E-02 | 1.4912E-02 | -1.3913E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.07 | mm | 0.139 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens is made for 940 nm, and the printed focal lengths hold for that color, but the table
  prints the index at the d line (1.643 / 22.5; filter 1.517 / 64.2). 1.618 is used here: it is
  calculated from the printed focal lengths of the three elements (3.44, -2.05 and 1.50). For the
  filter 1.508 is the index of common glass at 940 nm. Then the focal length of the lens and the
  printed last distance fit too.
- The patent prints the radius of surface 7 as +14.641. This is a misprint, -14.641 is used here:
  only this gives the printed focal length 1.50 of the third element and the printed value -5.51 of
  HFOV/(R6/f).
