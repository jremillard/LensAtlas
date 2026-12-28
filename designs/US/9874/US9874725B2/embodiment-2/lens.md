# Wide-angle lens, 7 elements, 5.989 mm, f/1.4

- lens: US9874725B2/embodiment-2
- source: US9874725B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.989
- f_number: 1.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 5.989 mm at
f/1.4, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.91028933 | 0.913 | 1.661 / 20.4 | element 1, asphere |
| 2 | 14.4826153 | 1.595 | air | asphere |
| 3 | infinity | -0.342 | air | stop |
| 4 | 10.93820877 | 1.044 | 1.565 / 58 | element 2, asphere |
| 5 | -14.4494082 | 0.233 | air | asphere |
| 6 | 5.059972876 | 0.309 | 1.661 / 20.4 | element 3, asphere |
| 7 | 4.866862233 | 0.697 | air | asphere |
| 8 | -8.477556859 | 1.217 | 1.565 / 58 | element 4, asphere |
| 9 | -4.307936397 | 0.05 | air | asphere |
| 10 | 7.260784728 | 1.146 | 1.565 / 58 | element 5, asphere |
| 11 | 8.630842295 | 0.88 | air | asphere |
| 12 | 9.388679986 | 0.737 | 1.565 / 58 | element 6, asphere |
| 13 | -7.892702912 | 1.338 | air | asphere |
| 14 | -3.56254802 | 0.881 | 1.65 / 21.4 | element 7, asphere |
| 15 | 48.18184552 | 0.05 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 49.99995 | 7.360305E-03 | -2.957335E-04 | 1.101595E-05 | -4.4194E-07 |
| 2 | 27.9227 | 1.26425E-02 | -2.365793E-04 | 4.15008E-05 | 1.075296E-06 |
| 4 | 5.760561 | 3.922884E-03 | -2.120236E-04 | -7.05206E-06 | -1.240003E-06 |
| 5 | -49.99997 | -3.19294E-03 | 1.342868E-04 | -4.088117E-05 | -3.31994E-07 |
| 6 | 2.068416 | -1.662625E-02 | 5.650779E-05 | -2.577087E-04 | 1.805632E-05 |
| 7 | -3.949502 | -8.767811E-03 | -1.092252E-04 | -1.621837E-04 | 1.898995E-05 |
| 8 | -19.06515 | -3.386506E-03 | 5.513072E-05 | -6.157912E-05 | 7.020584E-06 |
| 9 | -2.272195 | -2.447066E-03 | -6.78111E-04 | 6.837325E-05 | -2.253792E-06 |
| 10 | -13.92674 | 3.588656E-04 | -6.574513E-05 | 9.885915E-07 | -1.48362E-08 |
| 11 | -49.9982 | -2.690186E-03 | -1.237698E-04 | -7.856537E-06 | 7.398782E-07 |
| 12 | -46.69414 | -1.958473E-03 | -2.683946E-04 | -1.179751E-05 | -1.297506E-06 |
| 13 | -2.244437 | -5.264652E-04 | -1.071231E-05 | -8.167301E-06 | -5.707084E-07 |
| 14 | -0.5972517 | -3.086291E-03 | 1.547117E-04 | -4.852919E-06 | -2.937905E-07 |
| 15 | -50 | -1.252305E-03 | 2.024692E-06 | 6.431002E-07 | -6.545012E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.9885 | mm | 0.024 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -28.161 | mm | 0.225 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.15 | mm | 0.0892 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -532.841 | mm | 4.26 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.978 | mm | 0.112 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 61.955 | mm | 0.496 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.684 | mm | 0.0615 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.027 | mm | 0.0402 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element1` (calculated -28.4073): patent's element focal length is at the 555
  nm reference; the printed index 1.661 is the d-line value (~0.8% off).
- **Doubtful value** `f_element7` (calculated -5.06949): patent's element focal length is at the 555
  nm reference; the printed index 1.65 is the d-line value (~0.8% off).
