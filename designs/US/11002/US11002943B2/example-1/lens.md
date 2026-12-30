# Miniature camera lens, 7 elements, 3.685 mm, f/2.04

- lens: US11002943B2/example-1
- source: US11002943B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.685
- f_number: 2.04
- half_field_deg: 40.8
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 3.685 mm at f/2.04, with a
half field of 40.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.30380276 | 0.4873118 | 1.546 / 56.114 | element 1, asphere |
| 2 | 4.10661787 | 0.02 | air | asphere |
| 3 | 3.13219869 | 0.15 | 1.669 / 20.353 | element 2, asphere |
| 4 | 1.99733595 | 0.1652259 | air | stop, asphere |
| 5 | 3.1434573 | 0.2269519 | 1.546 / 56.114 | element 3, asphere |
| 6 | 5.17017622 | 0.2383823 | air | asphere |
| 7 | -18.619397 | 0.2512803 | 1.546 / 56.114 | element 4, asphere |
| 8 | -13.597043 | 0.242844 | air | asphere |
| 9 | -3.8728179 | 0.23 | 1.658 / 21.494 | element 5, asphere |
| 10 | -6.4514212 | 0.1738361 | air | asphere |
| 11 | 3.37627601 | 0.3819845 | 1.658 / 21.494 | element 6, asphere |
| 12 | 3.69563051 | 0.2187456 | air | asphere |
| 13 | 1.64903762 | 0.4758711 | 1.537 / 55.711 | element 7, asphere |
| 14 | 1.23703219 | 0.1960644 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.197 |  |
| 16 | infinity | 0.6315021 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.04855 | -1.04E-02 | 7.9678E-02 | -4.4646E-01 | 1.099882E+00 | -1.60116E+00 | 1.122811E+00 | -3.3899E-01 |
| 2 | -11.0924 | -1.2752E-01 | 1.67469E-01 | 1.10923E-01 | -1.28207E+00 | 2.595792E+00 | -2.35953E+00 | 8.04002E-01 |
| 3 | -1.78612 | -1.5851E-01 | 3.72646E-01 | -4.1814E-01 | 5.73916E-01 | -8.8442E-01 | 1.331314E+00 | -8.0599E-01 |
| 4 | 0.5857 | -6.147E-02 | 1.50875E-01 | 4.9867E-02 | -7.429E-02 | -5.6511E-01 | 2.092798E+00 | -1.36903E+00 |
| 5 | 3.760167 | -1.0504E-01 | 1.75441E-01 | -1.2896E+00 | 5.059804E+00 | -1.08279E+01 | 1.259218E+01 | -5.43044E+00 |
| 6 | 0.084295 | -7.194E-02 | -2.894E-02 | 1.70897E-01 | -9.4476E-01 | 3.211016E+00 | -4.65595E+00 | 3.037354E+00 |
| 7 | 0.00000000545 | -1.4415E-01 | -1.3498E-01 | 1.06142E-01 | -2.3108E-01 | 6.96801E-01 | -5.8859E-01 | 1.53297E-01 |
| 8 | -0.0000000052 | -1.0523E-01 | -5.764E-02 | -2.7895E-01 | 5.81635E-01 | -3.4032E-01 | 7.4355E-02 | -4.28E-03 |
| 9 | -0.32032 | -9.812E-02 | 2.88941E-01 | -1.04554E+00 | 1.187968E+00 | -4.4999E-01 | -9.128E-02 | 6.2806E-02 |
| 10 | 8.754232 | -1.5044E-01 | 2.0833E-01 | -4.6969E-01 | 5.43726E-01 | -2.9268E-01 | 7.2698E-02 | -6.79E-03 |
| 11 | -50 | 1.23875E-01 | -5.262E-01 | 6.71582E-01 | -5.4174E-01 | 2.52604E-01 | -6.038E-02 | 5.742E-03 |
| 12 | -34.5841 | 4.6016E-02 | -2.6854E-01 | 3.01454E-01 | -1.998E-01 | 7.6707E-02 | -1.561E-02 | 1.299E-03 |
| 13 | -0.95155 | -4.722E-01 | 1.87431E-01 | -7.25E-03 | -1.893E-02 | 7.221E-03 | -1.24E-03 | 1.06E-04 |
| 14 | -1.03036 | -4.3108E-01 | 2.75378E-01 | -1.3928E-01 | 5.0665E-02 | -1.212E-02 | 1.769E-03 | -1.4E-04 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | -3.7E-06 |
| 14 | 4.72E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.685 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.293 | mm | 0.0263 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.705 | mm | 0.0696 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.115 | mm | 0.113 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 90.636 | mm | 0.725 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.266 | mm | 0.122 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 40.265 | mm | 0.322 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -15.456 | mm | 0.124 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.8 deg | 3.261 | mm | 0.0652 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Index: the patent does not say for which light it is. 4 of the 5 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
