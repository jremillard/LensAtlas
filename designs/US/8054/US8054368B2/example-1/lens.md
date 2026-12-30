# Miniature camera lens, 4 elements, 5.277 mm, f/2.8

- lens: US8054368B2/example-1
- source: US8054368B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.277
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging system, imaging apparatus,
portable terminal apparatus, onboard apparatus, and medical apparatus". It has 4 elements and 8
aspheric surfaces. The focal length is 5.277 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.119 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.07 | 1.11 | 1.47136 / 76.6 | element 1, asphere |
| 2 | -15.959 | 0.8 | air | asphere |
| 3 | -2.162 | 0.679 | 1.60595 / 27 | element 2, asphere |
| 4 | -9.117 | 0.1 | air | asphere |
| 5 | 6.048 | 1 | 1.51007 / 56.2 | element 3, asphere |
| 6 | 29.492 | 0.314 | air | asphere |
| 7 | 2.16 | 1.1 | 1.51007 / 56.2 | element 4, asphere |
| 8 | 1.782 | 0.7 | air | asphere |
| 9 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.376 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.2112974 | -0.02464958 | 0.05275897 | -0.12023671 | 0.05100521 | 0.04176113 | -0.01010916 | -0.04612620 | 0.01953189 |
| 2 | -11.003433 | -0.00475970 | -0.02553074 | -0.01379899 | -0.01198224 | 0.00539686 | 0.01124139 | -0.01613398 | 0.00437339 |
| 3 | 0.5512739 | -0.00118810 | -0.13263220 | 0.10838046 | 0.00206148 | -0.04216384 | 0.00198517 | 0.04783041 | -0.02009110 |
| 4 | -10.27864 | -0.10122820 | -0.11447178 | 0.12665960 | 0.00449924 | -0.02944682 | -0.00473446 | 0.00920799 | 0.00141127 |
| 5 | -51.089633 | -0.13043949 | 0.06749931 | 0.00339300 | -0.01076773 | -0.00966040 | -0.00019870 | 0.00284438 | -0.00122221 |
| 6 | 9.0261225 | -0.01717648 | -0.00600583 | -0.00521320 | -0.00090616 | -0.00162871 | -0.00057243 | 0.00043875 | -0.00004603 |
| 7 | -11.069779 | 0.03412823 | -0.07001306 | -0.00663654 | 0.00200906 | 0.00239877 | -0.00064428 | -0.00007006 | 0.00007089 |
| 8 | -5.2265316 | 0.03095479 | -0.07589071 | 0.02710552 | -0.00354984 | -0.00120134 | 0.00045058 | 0.00008157 | -0.00003850 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.277 | mm | 0.0211 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent widens the image points on purpose and restores the picture by calculation. So the rays
  do not meet in a point.
- The formula of the asphere is printed as a picture. K is taken as the printed value less 1, as in
  Example 2.
