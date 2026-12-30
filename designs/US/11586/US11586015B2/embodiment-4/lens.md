# Miniature camera lens, 6 elements, 2.95 mm, f/1.77

- lens: US11586015B2/embodiment-4
- source: US11586015B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 1.77
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic device comprising same". It has 6 elements and 11 aspheric surfaces. The focal length is
2.95 mm at f/1.77, with a half field of 39.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | infinity | 0.25 | 1.63915 / 23.51 | 1 in the patent, element 1, asphere |
| 3 | 28.954 | 0.025 | air | 2 in the patent, asphere |
| 4 | 1.991 | 0.712 | 1.54401 / 55.91 | 3 in the patent, element 2, asphere |
| 5 | -2.552 | 0.025 | air | 4 in the patent, asphere |
| 6 | 2.801 | 0.21 | 1.6504 / 21.47 | 5 in the patent, element 3, asphere |
| 7 | 1.255 | 0.407 | air | 6 in the patent, asphere |
| 8 | -59.51 | 0.31 | 1.61444 / 25.94 | 7 in the patent, element 4, asphere |
| 9 | -90.996 | 0.148 | air | 8 in the patent, asphere |
| 10 | -8.649 | 0.49 | 1.54401 / 59.91 | 9 in the patent, element 5 |
| 11 | -1.044 | 0.238 | air | 10 in the patent, asphere |
| 12 | 3.142 | 0.35 | 1.54401 / 59.91 | 11 in the patent, element 6, asphere |
| 13 | 0.783 | 0.366 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.2 | 13 in the patent |
| 15 | infinity | 0.52 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -0.1598326 | 0.102029578 | 0.274633817 | -1.31769105 | 3.03391765 | -3.95992105 | 2.95622266 | -1.19288563 | 0.201368819 |
| 3 | 0 | -0.6369551 | 2.86695314 | -9.5830525 | 21.6978878 | -30.6951913 | 25.2709957 | -10.4006568 | 1.37246107 |  |
| 4 | -4.40393732 | -0.51204374 | 3.21990919 | -12.8885822 | 35.8715352 | -71.0259588 | 97.9421948 | -89.7313425 | 48.9687632 | -12.035051 |
| 5 | 1.91421711 | 0.145638498 | -1.43923065 | 5.58768042 | -13.5668214 | 20.811283 | -19.6611716 | 10.3982198 | -2.36349605 |  |
| 6 | -98.9999673 | 0.261030153 | -3.03293916 | 12.5698892 | -33.8843785 | 63.9791496 | -82.4996604 | 68.5510905 | -32.8827775 | 6.8748258 |
| 7 | -3.54935318 | -0.2172608 | 0.353208769 | -1.01707615 | 3.58513862 | -7.49411912 | 9.04580497 | -6.11919157 | 2.0844884 | -0.26806353 |
| 8 | 0 | -0.07978167 | 0.08664815 | -0.00387378 | -1.23682268 | 4.64918662 | -8.64915371 | 8.79525636 | -4.45798546 | 0.849938617 |
| 9 | -1.76527394 | -0.13828067 | 0.075783532 | 0.13455266 | -0.81016726 | 1.05722949 | 0.003352049 | -1.3316086 | 1.29673744 | -0.39337871 |
| 11 | -6.57207129 | -0.25336227 | 0.55021389 | -0.68040551 | 0.42033188 | 0.230220326 | -0.53360342 | 0.311361424 | -0.09220729 | 0.009892929 |
| 12 | -0.88730176 | -0.48623482 | 0.493955505 | -0.42589963 | 0.257979646 | -0.0831965 | 0.008184773 | 0.002484068 | -0.00075966 | 6.03e-05 |
| 13 | -4.49100937 | -0.24052702 | 0.24531222 | -0.19062251 | 0.101095 | -0.03545966 | 0.007883065 | -0.00102401 | 6.55e-05 | -1.25e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop is a row of its own in front of the lens in the patent, 0.05 in front of the first lens
  surface. It is surface 1 here, so every lens surface has a number that is higher by one than in
  the patent.
