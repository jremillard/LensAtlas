# Miniature camera lens, 6 elements, 4.087 mm, f/2.04

- lens: US10025074B2/example-6
- source: US10025074B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.087
- f_number: 2.04
- half_field_deg: 43.08
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Imaging lens and imaging unit". It has
6 elements and 12 aspheric surfaces. The focal length is 4.087 mm at f/2.04, with a half field of
43.08 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.29 | air |  |
| 2 | infinity | -0.29 | air | stop |
| 3 | 1.7219 | 0.604 | 1.543 / 56 | element 1, asphere |
| 4 | 17.4305 | 0.03 | air | asphere |
| 5 | 7.3719 | 0.217 | 1.65 / 21.5 | element 2, asphere |
| 6 | 3.0671 | 0.37 | air | asphere |
| 7 | -60.5436 | 0.4 | 1.543 / 56 | element 3, asphere |
| 8 | -34.4443 | 0.105 | air | asphere |
| 9 | 7.5087 | 0.31 | 1.635 / 23.9 | element 4, asphere |
| 10 | 5.8042 | 0.377 | air | asphere |
| 11 | -100 | 0.725 | 1.534 / 55.64 | element 5, asphere |
| 12 | -2.8342 | 0.373 | air | asphere |
| 13 | 2.1506 | 0.592 | 1.534 / 55.64 | element 6, asphere |
| 14 | 1.0567 | 0.679 | air | asphere |
| 15 | infinity | 0.11 | 1.514 / 51.4 |  |
| 16 | infinity | 0.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.1628 | 0 | -4.8659E-03 | 0 | 1.32146E-02 | 0 | -3.67945E-02 | 0 |
| 4 | 10 | 0 | -2.09606E-02 | 0 | 1.93505E-02 | 0 | -3.1148E-03 | 0 |
| 5 | -10 | 0 | -2.20114E-02 | 0 | 4.83575E-02 | 0 | -3.96278E-02 | 0 |
| 6 | -20 | 0 | 7.45178E-02 | 0 | 9.21614E-02 | 0 | -6.38556E-01 | 0 |
| 7 | -10 | 0 | -2.4134E-02 | 0 | -3.10087E-02 | 0 | -2.97868E-02 | 0 |
| 8 | 10 | 0 | -7.68794E-02 | 0 | 1.24016E-02 | 0 | 4.03982E-02 | 0 |
| 9 | -10 | 4.41864E-03 | -1.34331E-01 | -2.10785E-01 | 3.18253E-01 | 4.52705E-02 | -1.47077E-01 | -7.64745E-02 |
| 10 | 7.3733 | 4.3871E-02 | -2.31391E-01 | 5.668E-02 | 4.24191E-02 | 1.76173E-02 | -2.30564E-02 | -4.48255E-03 |
| 11 | -10 | -1.54393E-02 | 6.91055E-02 | -1.21074E-01 | 2.0562E-02 | 2.9939E-02 | 3.92237E-03 | -1.15951E-02 |
| 12 | -10 | -1.00464E-01 | 2.40486E-02 | -7.79198E-03 | -1.71598E-02 | 1.34059E-02 | 1.04849E-02 | -2.11968E-03 |
| 13 | -0.6495 | -6.16964E-02 | -3.78596E-01 | 1.58862E-01 | 3.56669E-02 | -5.15966E-03 | -1.14001E-02 | 4.80217E-04 |
| 14 | -4.0636 | 4.39242E-03 | -1.85347E-01 | 1.00897E-01 | 2.77047E-02 | -3.81407E-02 | 8.44647E-03 | 1.95678E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 2.67131E-02 | 0 | -2.0735E-03 | 0 | -9.9283E-03 | 0 | 0 |
| 4 | -2.70219E-02 | 0 | 1.21655E-02 | 0 | -5.9624E-03 | 0 | 5.51914E-06 |
| 5 | 9.45418E-02 | 0 | -1.41545E-01 | 0 | 1.01735E-01 | 0 | -2.90403E-02 |
| 6 | 1.85991E+00 | 0 | -2.73398E+00 | 0 | 2.05419E+00 | 0 | -6.13763E-01 |
| 7 | 6.18348E-02 | 0 | -1.11968E-01 | 0 | 7.88884E-02 | 0 | -5.66499E-03 |
| 8 | -1.44296E-01 | 0 | 7.9818E-02 | 0 | 9.70643E-03 | 0 | -1.00559E-02 |
| 9 | 1.73034E-02 | 4.74173E-02 | 9.29146E-03 | 2.07558E-03 | -2.70992E-04 | -1.56437E-02 | -8.5484E-03 |
| 10 | -1.04531E-02 | 2.4289E-03 | 6.72933E-04 | 1.36189E-03 | 4.26862E-03 | 1.51845E-03 | -4.40505E-04 |
| 11 | -2.81381E-03 | 2.7798E-03 | -2.35478E-03 | 1.65527E-03 | -1.14902E-03 | 6.53063E-04 | 2.798E-04 |
| 12 | -2.74017E-03 | -5.41162E-04 | -7.40044E-05 | 3.46075E-04 | 8.01333E-05 | -5.43975E-05 | -3.23396E-06 |
| 13 | 1.29283E-03 | 2.41309E-05 | -1.11053E-04 | 1.63253E-06 | 5.45419E-06 | -6.57496E-07 | 1.15973E-08 |
| 14 | 2.19223E-04 | 4.94382E-05 | -1.19188E-04 | -2.76086E-06 | 1.23641E-05 | -3.43469E-07 | -3.76097E-07 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 5.803E-07 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 8.6516E-03 | 1.12682E-02 | 5.79688E-03 | -1.04125E-02 |
| 10 | -1.20385E-03 | -9.04344E-04 | -4.69784E-05 | 3.83496E-04 |
| 11 | -4.69797E-05 | -1.58494E-04 | -2.00211E-05 | 3.39581E-05 |
| 12 | 1.08593E-06 | 7.50609E-07 | -1.85583E-07 | -7.24628E-08 |
| 13 | 1.13287E-09 | -1.24697E-09 | -1.57686E-10 | 9.03549E-11 |
| 14 | -4.13664E-09 | 2.15603E-11 | 3.73175E-10 | 2.14682E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.087 | mm | 0.0163 | printed | lens table of Example 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -8.239 | mm | 0.0659 | printed | lens table of Example 6 in text.md |
| f_element4 | focal length of element 4 in air |  | -43.333 | mm | 0.347 | printed | lens table of Example 6 in text.md |
| f_element6 | focal length of element 6 in air |  | -4.792 | mm | 0.0383 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks surface 2 as
  the stop (STO).
