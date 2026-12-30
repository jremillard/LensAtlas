# Miniature camera lens, 4 elements, 0.9906 mm, f/2.2004

- lens: US11550120B2/table-15
- source: US11550120B2
- example: Table 9, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.9906
- f_number: 2.2004
- half_field_deg: 39.3625
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 4 elements and 5 aspheric surfaces. The focal length is 0.9906 mm at
f/2.2004, with a half field of 39.3625 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number 2.2004 (focal length divided by entrance pupil diameter).
- Half field: 39.3625 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 0.755560397 | 0.22 | 1.535 / 55.69 | element 1, asphere |
| 3 | -3.24140231 | -0.012 | air | asphere |
| 4 | infinity | 0.17 | air |  |
| 5 | -0.385118635 | 0.269 | 1.567 / 37.32 | element 2, asphere |
| 6 | -0.237712279 | 0.027 | air | asphere |
| 7 | 1.219426548 | 0.141 | 1.661 / 20.37 | element 3, asphere |
| 8 | 0.363399746 | 0.091 | air | asphere |
| 9 | infinity | 0.145 | 1.517 / 64.14 | element 4 |
| 10 | infinity | 0.395 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -8.631669E-01 | 6.436758E-01 | -1.596018E+02 | 8.206267E+03 | -2.409029E+05 | 3.815874E+06 | -3.058215E+07 | 9.651955E+07 | 0 | 0 |
| 3 | 116.3816 | -5.315387E+00 | 2.397679E+02 | -9.011746E+03 | 2.309418E+05 | -5.724754E+06 | 1.150791E+08 | -1.019396E+09 | 0 | 0 |
| 5 | -14.22326 | -2.455783E+01 | 1.760403E+02 | 7.924923E+03 | -3.556752E+05 | 6.763793E+06 | -5.777439E+07 | 4.515604E+07 | 3.016566E+09 | -1.714271E+10 |
| 6 | -3.900128 | -2.061046E+01 | 4.541373E+02 | -7.925713E+03 | 8.742615E+04 | -5.637757E+05 | 2.305535E+06 | -6.075618E+06 | -8.395059E+06 | 1.332777E+08 |
| 7 | -388.716 | -3.063321E+00 | 2.2798E+01 | -1.605901E+02 | 4.024252E+02 | -1.022838E+03 | 1.137147E+04 | 5.001461E+04 | -1.233233E+06 | 3.972734E+06 |
| 8 | -11.016 | -4.563956E+00 | 3.798765E+01 | -2.538782E+02 | 1.006696E+03 | -2.139985E+03 | 1.678984E+03 | -7.132659E+02 | 5.32476E+03 | -4.70086E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9906 | mm | 0.00396 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- A14 of surface 5 is printed as "-5.7774.39E+07"; -5.777439E+07 is used.
