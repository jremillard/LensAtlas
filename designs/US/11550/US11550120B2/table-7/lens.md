# Miniature camera lens, 4 elements, 1.0044 mm, f/2.29

- lens: US11550120B2/table-7
- source: US11550120B2
- example: Table 5, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0044
- f_number: 2.29
- half_field_deg: 38.9681
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 4 elements and 6 aspheric surfaces. The focal length is 1.0044 mm at
f/2.29, with a half field of 38.9681 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number 2.29 (focal length divided by entrance pupil diameter).
- Half field: 38.9681 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 0.832964003 | 0.178 | 1.535 / 56.049 | element 1, asphere |
| 3 | -2.814919865 | -0.011 | air | asphere |
| 4 | infinity | 0.192 | air |  |
| 5 | -0.417824581 | 0.293 | 1.535 / 56.049 | element 2, asphere |
| 6 | -0.206205191 | 0.027 | air | asphere |
| 7 | 2.866406055 | 0.141 | 1.671 / 19.233 | element 3, asphere |
| 8 | 0.35317029 | 0.091 | air | asphere |
| 9 | infinity | 0.145 | 1.517 / 64.137 | element 4 |
| 10 | infinity | 0.399 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.03772566 | 1.208005E+00 | -1.08957E+02 | 4.350349E+03 | -1.822628E+05 | 4.309733E+06 | -4.914249E+07 | 2.118351E+08 | 0 | 0 |
| 3 | 24.82659 | -2.896627E+00 | 8.47911E+01 | -6.099807E+03 | 2.477301E+05 | -5.903811E+06 | 7.627264E+07 | -4.153807E+08 | 0 | 0 |
| 5 | -3.098837 | -8.069277E+00 | -1.040864E+02 | 8.963435E+03 | -3.224346E+05 | 6.69713E+06 | -6.31575E+07 | -5.057425E+07 | 5.400457E+09 | -2.786234E+10 |
| 6 | -4.311736 | -2.168556E+01 | 4.560235E+02 | -7.777411E+03 | 8.680706E+04 | -5.845315E+05 | 2.294314E+06 | -4.241519E+06 | 1.160409E+06 | 1.649246E+06 |
| 7 | -104.9793 | -4.912998E+00 | 2.819338E+01 | -1.404312E+02 | 4.589767E+02 | -1.705293E+03 | -6.215813E+03 | 1.370716E+05 | -5.778384E+05 | 7.660832E+05 |
| 8 | -11.09668 | -5.429717E+00 | 4.029712E+01 | -2.521708E+02 | 1.002381E+03 | -2.214136E+03 | 1.748449E+03 | 1.87421E+02 | 8.991064E+03 | -1.983525E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0044 | mm | 0.00502 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
