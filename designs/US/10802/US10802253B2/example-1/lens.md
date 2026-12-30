# Wide-angle lens, 6 elements, 2.67 mm, f/2.2

- lens: US10802253B2/example-1
- source: US10802253B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.67
- f_number: 2.2
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and 12
aspheric surfaces. The focal length is 2.67 mm at f/2.2, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.2359 | 0.3689 | 1.639 / 23.25 | element 1, asphere |
| 2 | -4.9581 | 0.1897 | air | asphere |
| 3 | 1.1519 | 0.3032 | 1.661 / 20.37 | element 2, asphere |
| 4 | 1.0300 | 0.3566 | air | asphere |
| 5 | infinity | 0.0736 | air | stop |
| 6 | 3.1743 | 0.6012 | 1.544 / 55.86 | element 3, asphere |
| 7 | -1.6683 | 0.4407 | air | asphere |
| 8 | -1.2266 | 0.3 | 1.661 / 20.37 | element 4, asphere |
| 9 | -2.7533 | 0.0228 | air | asphere |
| 10 | -1.4147 | 0.4493 | 1.535 / 55.66 | element 5, asphere |
| 11 | -1.5033 | 0.0487 | air | asphere |
| 12 | 1.3287 | 0.9679 | 1.614 / 25.58 | element 6, asphere |
| 13 | 1.5009 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 15 | infinity | 0.4425 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.56921 | 1.908556E-01 | -1.564168E-01 | 1.043197E-01 | -4.681788E-02 | 1.262595E-02 | -1.767654E-03 | 8.89725E-05 |
| 2 | 0 | 2.367463E-01 | -2.655881E-01 | 2.498972E-01 | -1.662623E-01 | 6.922595E-02 | -1.586973E-02 | 1.504538E-03 |
| 3 | 0 | -9.570454E-02 | -2.868712E-01 | 4.316098E-01 | -8.396602E-01 | 9.470486E-01 | -4.363544E-01 | 3.376562E-02 |
| 4 | 0 | -1.68074E-01 | -5.126168E-02 | 6.789455E-01 | -4.202887E+00 | 1.412197E+01 | -2.305579E+01 | 1.814219E+01 |
| 6 | 0 | -2.376226E-02 | 8.790147E-02 | -7.331799E-01 | 1.997164E+00 | -4.489499E+00 | 8.259229E+00 | -7.105242E+00 |
| 7 | -0.4849741 | -1.647497E-01 | -2.316727E-02 | -2.691108E-01 | 1.426761E+00 | -3.949564E+00 | 4.836672E+00 | -2.044674E+00 |
| 8 | 0 | -8.536148E-01 | 2.233451E+00 | -6.766883E+00 | 1.857948E+01 | -2.886995E+01 | 2.302944E+01 | -7.36979E+00 |
| 9 | -20.89906 | -4.113036E-01 | 7.1498E-01 | -3.248501E+00 | 7.474513E+00 | -7.919627E+00 | 4.023808E+00 | -8.006114E-01 |
| 10 | 0 | 1.132747E+00 | -2.653945E+00 | 3.793494E+00 | -3.491914E+00 | 2.161844E+00 | -8.210451E-01 | 1.400137E-01 |
| 11 | 0 | -2.270134E-01 | 1.275522E+00 | -2.027356E+00 | 1.659992E+00 | -7.094939E-01 | 1.441717E-01 | -9.630467E-03 |
| 12 | -15.88819 | -3.998492E-02 | -1.089163E-01 | 1.270213E-01 | -6.818793E-02 | 2.018252E-02 | -3.149637E-03 | 2.015773E-04 |
| 13 | -0.8126016 | -2.214474E-01 | 9.46531E-02 | -3.342639E-02 | 8.368758E-03 | -1.381228E-03 | 1.300845E-04 | -5.202592E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.67 | mm | 0.0191 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 3.26 | mm | 0.0652 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
