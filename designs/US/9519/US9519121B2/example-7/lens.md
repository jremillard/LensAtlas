# Wide-angle lens, 5 elements, 0.915 mm, f/2.42

- lens: US9519121B2/example-7
- source: US9519121B2
- example: Example 7, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.915
- f_number: 2.42
- half_field_deg: 101.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 5 elements and 8 aspheric surfaces. The focal length is 0.915 mm at f/2.42, with a half field of
101.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 101.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.06439 | 1.00001 | 1.7725 / 49.6 | element 1 |
| 2 | 2.6 | 2.01832 | air |  |
| 3 | -7.69216 | 0.59999 | 1.53391 / 55.89 | element 2, asphere |
| 4 | 0.83545 | 0.48572 | air | asphere |
| 5 | 0.95617 | 1.30949 | 1.61399 / 25.53 | element 3, asphere |
| 6 | 5.28455 | 0.09979 | air | asphere |
| 7 | infinity | 0.23401 | air | stop |
| 8 | -5.16426 | 1.09024 | 1.53391 / 55.89 | element 4, asphere |
| 9 | -0.72347 | 0.15 | air | asphere |
| 10 | -6.08191 | 0.3 | 1.61399 / 25.53 | element 5, asphere |
| 11 | 111111.1111 | 1.09402 | air | asphere |
| 12 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.02834 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.1119733E-01 | -1.3022017E-01 | 4.2822501E-02 | 4.6809971E-03 | -3.1152783E-03 | 7.9760689E-04 | -4.3175837E-05 |
| 4 | -1 | 3.4512988E-01 | -9.7431406E-01 | 5.6482891E-01 | 1.9215366E-01 | -8.1365403E-02 | -3.1728272E-01 | -6.4623927E-02 |
| 5 | -1 | 2.0826617E-01 | -5.8518478E-01 | 5.0603098E-01 | 3.9122014E-01 | -5.3804646E-01 | -1.2053134E-01 | 1.7071922E-01 |
| 6 | -1 | -1.7504938E-01 | 1.7649369E+00 | -4.4529469E+00 | 1.2886406E-01 | 1.5690629E+01 | 4.0822554E+00 | -3.1932753E+01 |
| 8 | -1 | -1.0404202E-01 | 6.3137577E-01 | -5.6738996E+00 | 2.1960247E+01 | -5.4416055E+01 | 1.1129249E+02 | -3.0910894E+02 |
| 9 | -1 | 1.4381612E-01 | -7.8188222E-01 | 2.317661E+00 | -3.5646776E+00 | 1.5072179E+00 | 8.2354192E-01 | 1.2729108E+00 |
| 10 | -1 | 0 | -4.8323397E-02 | 0 | 5.6219863E-03 | 0 | -3.1487612E-03 | 0 |
| 11 | -1 | 0 | -9.6547188E-02 | 0 | 1.8421097E-02 | 0 | -5.3758859E-03 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -2.8503989E-04 | -7.472103E-05 | -1.1521656E-05 | 1.2116583E-05 | 1.456422E-05 | 5.3918449E-06 | 1.7554585E-07 |
| 4 | 2.9829463E-01 | 1.5224705E-02 | 9.1528695E-02 | -9.9228615E-02 | -7.1484569E-02 | -5.8263578E-02 | 6.062871E-02 |
| 5 | 1.2588689E-02 | 1.5591105E-01 | 1.4420924E-01 | -1.3626029E-01 | 4.722696E-02 | -8.2799798E-02 | -4.2027702E-02 |
| 6 | -2.5301148E+00 | -4.6716411E+01 | -1.4862025E+01 | 7.1817129E+01 | 1.8482812E+02 | 1.0009882E+02 | -2.6476893E+02 |
| 8 | 7.2392775E+02 | 3.8415921E+02 | -6.1552939E+03 | 1.0978515E+04 | -5.1735949E+03 | 7.0024296E+03 | -2.7107752E+04 |
| 9 | -1.6953375E+00 | -4.6734703E+00 | 6.780558E+00 | -1.577267E+00 | -7.0901425E-03 | -8.8382852E-01 | -4.3641373E-01 |
| 10 | -7.1551171E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | -1.5168222E-03 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -6.8434799E-07 | -7.5742974E-07 | -1.6614924E-07 | 1.3877609E-07 |
| 4 | 5.0012246E-02 | -7.4819621E-02 | 5.6680803E-02 | -1.7956712E-02 |
| 5 | -5.4378008E-02 | -2.0078399E-01 | 5.1014631E-01 | -2.3953553E-01 |
| 6 | 2.8886764E+02 | 1.0239242E+03 | -3.6822467E+03 | 2.3750628E+03 |
| 8 | 8.1622242E+03 | 5.7442525E+04 | -7.1216364E+04 | 2.5217866E+04 |
| 9 | -1.1162556E-01 | 8.822476E-01 | 2.1362949E-01 | -3.6048832E-01 |
| 10 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.915 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
