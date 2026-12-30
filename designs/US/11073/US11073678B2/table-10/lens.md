# Miniature camera lens, 4 elements, 2.1 mm

- lens: US11073678B2/table-10
- source: US11073678B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- half_field_deg: 49.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.1 mm, with a half field of 49.75
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 49.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.3355 | 0.4971 | 1.67 / 20.4 | element 1, asphere |
| 2 | -3.7769 | 0.715 | air | asphere |
| 3 | infinity | 0.2978 | air | stop |
| 4 | 21.3506 | 0.6838 | 1.55 / 56.1 | element 2, asphere |
| 5 | -18.3953 | 0.2462 | air | asphere |
| 6 | 32.2900 | 0.8165 | 1.55 / 56.1 | element 3, asphere |
| 7 | -0.7676 | 0.05 | air | asphere |
| 8 | 1.0699 | 0.35 | 1.67 / 20.4 | element 4, asphere |
| 9 | 0.4848 | 0.4836 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -5.9209 | 5.9287E-02 | -2.0174E-02 | 4.2727E-03 | -5.2417E-04 | 2.8305E-05 | 0 |
| 2 | -18.3707 | 6.1108E-02 | -3.6796E-02 | 1.3571E-02 | -3.0424E-03 | 3.7325E-04 | -1.8737E-05 |
| 4 | 20.3667 | -1.4881E-01 | 5.6854E-03 | 9.3982E-02 | -9.8729E-01 | 1.7037E+00 | -8.9382E-01 |
| 5 | 7.9284 | -8.1807E-02 | -1.2782E-01 | -1.4113E-01 | 3.7543E-01 | -3.9943E-01 | 1.4407E-01 |
| 6 | 0 | 2.3366E-01 | -3.6276E-01 | 3.5094E-01 | -2.1112E-01 | 6.4604E-02 | -7.5356E-03 |
| 7 | -4.3338 | -3.0842E-02 | 3.8916E-02 | 1.3186E-02 | 4.4082E-03 | -1.047E-02 | 2.3714E-03 |
| 8 | -1.3881 | -4.2997E-01 | 2.4761E-01 | -1.5669E-01 | 7.6219E-02 | -1.8869E-02 | 1.7697E-03 |
| 9 | -3.0108 | -1.8845E-01 | 9.6846E-02 | -3.7668E-02 | 9.1271E-03 | -1.1786E-03 | 6.0656E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.0287 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.75 deg | 2.4 | mm | 0.048 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 2.101 mm and the rays meet; with the printed ones it is
  2.077 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
