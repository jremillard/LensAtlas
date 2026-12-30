# Wide-angle lens, 2 elements, 0.281 mm, f/3.21

- lens: US12174343B2/table-15
- source: US12174343B2
- example: Table 15, in text.md
- type: wide-angle lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.281
- f_number: 3.21
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ikemori; Keiji from the patent "Imaging optical system". It has 2 elements and
6 aspheric surfaces. The focal length is 0.281 mm at f/3.21, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0495 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air |  |
| 2 | infinity | 0.148 | 1.5311 / 55.634 | asphere |
| 3 | infinity | 0.064 | air | asphere |
| 4 | -0.43552 | 0.167 | 1.6349 / 23.945 | element 1, asphere |
| 5 | -0.24944 | 0.03 | air | asphere |
| 6 | 6 | 0.099 | air |  |
| 7 | 0.88007 | 0.308 | 1.5311 / 55.634 | element 2, asphere |
| 8 | -0.19526 | 0.156 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 6.3833E+00 | 6.0877E+01 | 2.0059E+01 | 2.0564E+02 | -1.7292E+04 | -5.5077E+04 |
| 3 | 0 | 3.4041E+01 | 5.7955E+02 | 1.2425E+04 | 7.7665E+05 | 4.9493E+07 | 4.1164E+09 |
| 4 | -3.3331 | 2.1316E+00 | -1.5054E+02 | -1.0588E+04 | -8.2216E+05 | -5.3972E+07 | -2.872E+09 |
| 5 | 2.9591 | 1.7724E+01 | 2.0762E+03 | -6.0037E+04 | -2.5347E+07 | 3.1934E+09 | -5.753E+10 |
| 7 | -17.3616 | -3.4555E+01 | 2.5214E+03 | -1.2066E+05 | -1.1444E+07 | 9.9294E+08 | -1.6919E+10 |
| 8 | -0.441331964 | 1.3219E+01 | 1.9084E+01 | -3.8121E+03 | -5.3213E+04 | 1.4105E+06 | 1.3602E+06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.281 | mm | 0.006 | printed | lens table of Table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
