# Miniature camera lens, 3 elements, 1.4 mm, f/2.73

- lens: US11733485B2/table-3
- source: US11733485B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.4
- f_number: 2.73
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 1.38 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.0009 from surface 1.
- Stop: surface 3.
- F-number 2.73 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 8, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4532 | 0.3131 | 1.54 / 56.0 | element 1, asphere |
| 2 | -2.7837 | 0.03 | air | asphere |
| 3 | infinity | 0.1406 | air | stop |
| 4 | -0.2526 | 0.23 | 1.67 / 20.0 | element 2, asphere |
| 5 | -0.4499 | 0.03 | air | asphere |
| 6 | -2.7451 | 0.3027 | 1.62 / 25.5 | element 3, asphere |
| 7 | -2.4918 | 3.124722 | air | asphere |
| 8 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.1591 | 6.3484E-01 | 1.4358E+02 | -1.4315E+04 | 8.2659E+05 | -2.9314E+07 | 6.454E+08 | -8.6051E+09 | 6.3561E+10 | -1.9961E+11 |
| 2 | 21.5444 | -9.8971E-01 | -3.1025E+01 | -2.0226E+03 | 3.972E+05 | -3.0715E+07 | 1.2206E+09 | -2.6473E+10 | 2.9591E+11 | -1.322E+12 |
| 4 | -0.249 | 8.0139E+00 | 1.78E+02 | -3.0242E+04 | 2.3095E+06 | -9.9769E+07 | 2.4851E+09 | -3.2584E+10 | 1.5985E+11 | 2.6974E+11 |
| 5 | -8.1319 | 8.527E-01 | -1.8625E+02 | 8.4913E+03 | -2.5666E+05 | 5.3256E+06 | -7.1395E+07 | 5.8516E+08 | -2.6259E+09 | 4.8758E+09 |
| 6 | 19.9073 | 6.7281E+00 | -3.3602E+02 | 9.2624E+03 | -1.9522E+05 | 2.9516E+06 | -3.017E+07 | 1.9537E+08 | -7.1424E+08 | 1.1141E+09 |
| 7 | 3.7438 | -8.9244E-01 | -5.9931E+00 | 1.1831E+02 | -1.8614E+03 | 1.9382E+04 | -1.2895E+05 | 5.244E+05 | -1.185E+06 | 1.1421E+06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4 | mm | 0.0359 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 3.3894 for the last distance. There the rays do not meet: they come together
  3.1247 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 56.0 the focal length is
  1.373 mm and the rays meet; with the printed ones it is 1.39 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6.
- The patent prints two F-numbers: 9 at the image for this near object, and 2.73 for an object at
  infinity. The second one is the focal length divided by the entrance pupil diameter and is used
  here.
