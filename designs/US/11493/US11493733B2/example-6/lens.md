# Camera lens, 8 elements, 3.9 mm, f/1.7

- lens: US11493733B2/example-6
- source: US11493733B2
- example: Example 6, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 1.7
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens assembly".
It has 8 elements and 16 aspheric surfaces. The focal length is 3.95 mm at f/1.7, with a half field
of 36.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0859 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.815 | 0.665 | 1.55 / 56.1 | element 1, asphere |
| 2 | 10.61 | 0.1747 | air | asphere |
| 3 | -75.7663 | 0.235 | 1.67 / 20.4 | element 2, asphere |
| 4 | -402.586 | 0.035 | air | asphere |
| 5 | 12.9754 | 0.23 | 1.67 / 20.4 | element 3, asphere |
| 6 | 4.1623 | 0.1946 | air | asphere |
| 7 | 10.0556 | 0.395 | 1.55 / 56.1 | element 4, asphere |
| 8 | -9.8622 | 0.1144 | air | asphere |
| 9 | 12.3153 | 0.23 | 1.67 / 20.4 | element 5, asphere |
| 10 | 7.8052 | 0.1627 | air | asphere |
| 11 | 13.9287 | 0.2792 | 1.67 / 20.4 | element 6, asphere |
| 12 | 11.0809 | 0.2173 | air | asphere |
| 13 | 9.9433 | 0.3338 | 1.55 / 56.1 | element 7, asphere |
| 14 | -2.0721 | 0.3779 | air | asphere |
| 15 | -3.4417 | 0.3218 | 1.54 / 55.7 | element 8, asphere |
| 16 | 1.7572 | 0.2504 | air | asphere |
| 17 | infinity | 0.11 | 1.52 / 64.2 |  |
| 18 | infinity | 0.5032 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1126 | -1.151E-02 | 8.921E-03 | -4.187E-02 | 5.921E-02 | -5.451E-02 | 2.4989E-02 | -3.58E-03 | -1.38E-03 | 4.74E-04 |
| 2 | 14.0724 | -3.878E-02 | -1.642E-02 | 1.0522E-01 | -2.6815E-01 | 4.1372E-01 | -3.9853E-01 | 2.3337E-01 | -7.615E-02 | 1.0678E-02 |
| 3 | -96.1793 | -4.648E-02 | 4.0731E-02 | 7.8391E-02 | -4.348E-01 | 1.0867E+00 | -1.571E+00 | 1.3224E+00 | -6.0461E-01 | 1.169E-01 |
| 4 | -99 | 1.8721E-02 | -1.5095E-01 | 3.4597E-01 | -1.3444E+00 | 3.9593E+00 | -6.6086E+00 | 6.1906E+00 | -3.0726E+00 | 6.3308E-01 |
| 5 | -54.4846 | 4.101E-02 | -1.9367E-01 | 2.8545E-01 | -1.3483E+00 | 4.755E+00 | -8.5753E+00 | 8.4075E+00 | -4.3121E+00 | 9.0644E-01 |
| 6 | 0.2338 | -6.45E-03 | -5.835E-02 | 2.9341E-01 | -1.2622E+00 | 3.0574E+00 | -3.9284E+00 | 2.5433E+00 | -5.7403E-01 | -6.212E-02 |
| 7 | 76.0496 | -1.0465E-01 | 2.4375E-01 | -1.4681E+00 | 5.2362E+00 | -1.2412E+01 | 1.8978E+01 | -1.8018E+01 | 9.7196E+00 | -2.2656E+00 |
| 8 | 64.2839 | -2.1128E-01 | 2.0365E-01 | -5.7228E-01 | 1.2978E+00 | -2.3859E+00 | 3.2367E+00 | -2.9297E+00 | 1.5608E+00 | -3.6607E-01 |
| 9 | 25.4207 | -2.7187E-01 | 3.171E-01 | -1.1256E+00 | 2.3694E+00 | -2.9814E+00 | 2.0163E+00 | -4.337E-01 | -2.3536E-01 | 1.087E-01 |
| 10 | 6.125 | -1.717E-01 | 2.5596E-01 | -5.4869E-01 | 3.4752E-01 | 6.3088E-01 | -1.5731E+00 | 1.4413E+00 | -6.362E-01 | 1.1292E-01 |
| 11 | -8.1695 | -2.0297E-01 | 3.7872E-01 | -4.6971E-01 | 8.9148E-02 | 4.4808E-01 | -5.9038E-01 | 3.2084E-01 | -7.89E-02 | 6.955E-03 |
| 12 | -96.1153 | -2.2004E-01 | 1.8922E-01 | -6.588E-02 | -2.3978E-01 | 4.506E-01 | -3.662E-01 | 1.557E-01 | -3.271E-02 | 2.569E-03 |
| 13 | 32.3995 | 4.742E-03 | -1.3478E-01 | 1.3399E-01 | -9.572E-02 | 2.6291E-02 | 2.0525E-02 | -2.514E-02 | 1.0115E-02 | -1.43E-03 |
| 14 | -22.9247 | -6.353E-02 | 2.4191E-01 | -5.555E-01 | 7.1382E-01 | -5.442E-01 | 2.5038E-01 | -6.828E-02 | 1.0187E-02 | -6.4E-04 |
| 15 | -1.1453 | -1.96E-01 | 5.4397E-02 | 1.269E-02 | 9.175E-03 | -1.359E-02 | 5.453E-03 | -1.07E-03 | 1.07E-04 | -4.4E-06 |
| 16 | -11.0079 | -1.4263E-01 | 9.1659E-02 | -4.44E-02 | 1.6134E-02 | -4.44E-03 | 8.79E-04 | -1.2E-04 | 9.17E-06 | -3.3E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0661 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.3 %
  short (3.897 instead of 3.95 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 3.947 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
