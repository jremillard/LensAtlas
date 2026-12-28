# Miniature camera lens, 5 elements, 3.7 mm, f/1.78

- lens: US11402611B2/table-19
- source: US11402611B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 1.78
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system
and camera device including five lenses of ++-+-, ++--- or ++--+ refractive powers". It has 5
elements and 10 aspheric surfaces. The focal length is 3.7 mm at f/1.78, with a half field of 38.9
degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2222 | air | stop in the patent, stop |
| 2 | 1.6348 | 0.4529 | 1.54 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 2.1318 | 0.2884 | air | 2 in the patent, asphere |
| 4 | 2.4424 | 0.6727 | 1.54 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -9.084 | 0.03 | air | 4 in the patent, asphere |
| 6 | 4.8178 | 0.2643 | 1.66 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | 2.4204 | 0.5808 | air | 6 in the patent, asphere |
| 8 | -334.3239 | 0.7393 | 1.64 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | 9.5878 | 0.03 | air | 8 in the patent, asphere |
| 10 | 1.3081 | 0.4565 | 1.54 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | 1.1906 | 0.4743 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.3884 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.6908 | 2.0417E-01 | -2.8615E-01 | 3.0181E-01 | -2.803E-01 | 1.6974E-01 | -7.7751E-02 | 2.2056E-02 |
| 3 | -11.9613 | 7.4393E-02 | -2.098E-01 | 1.3787E-01 | -9.0528E-02 | 4.051E-03 | 5.4618E-02 | -2.1166E-02 |
| 4 | -13.4279 | 5.6547E-02 | -1.5774E-01 | 1.2312E-01 | -1.7358E-01 | 9.2043E-02 | 9.6567E-02 | -6.5875E-02 |
| 5 | -87.6338 | -9.5745E-02 | 1.395E-01 | -3.6205E-01 | 3.5479E-01 | -9.151E-02 | -3.1785E-02 | 1.2314E-02 |
| 6 | 16.052 | -1.0274E-01 | 2.7135E-01 | -6.7818E-01 | 1.0409E+00 | -1.0338E+00 | 6.1491E-01 | -1.74E-01 |
| 7 | -12.8529 | 9.1242E-02 | -5.4053E-02 | 1.5367E-01 | -3.1256E-01 | 3.4714E-01 | -2.0341E-01 | 4.7063E-02 |
| 8 | 13.3405 | 7.638E-02 | -2.8122E-01 | 5.5266E-01 | -1.119E+00 | 1.7618E+00 | -1.9347E+00 | 1.3454E+00 |
| 9 | -99 | -1.2244E-01 | 2.3567E-01 | -3.6808E-01 | 3.5119E-01 | -2.158E-01 | 8.4823E-02 | -2.051E-02 |
| 10 | -7.039 | -1.8655E-01 | 4.3349E-02 | -2.9365E-02 | 3.665E-02 | -1.9139E-02 | 5.1589E-03 | -7.753E-04 |
| 11 | -2.0554 | -2.4216E-01 | 1.2785E-01 | -5.1875E-02 | 1.4504E-02 | -2.5763E-03 | 3.1009E-04 | -3.0922E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -5.303E-01 | 8.9529E-02 |
| 9 | 2.7589E-03 | -1.5638E-04 |
| 10 | 6.22E-05 | -2.0896E-06 |
| 11 | 2.5568E-06 | -1.0741E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.76 | mm | 0.0781 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.61 | mm | 0.0289 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.7 | mm | 0.0616 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.56 | mm | 0.116 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 65.96 | mm | 0.528 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element1` (calculated 9.84102): indices printed to two decimals only (1.54),
  printed 9.76 vs 9.84 from the table.
- **Doubtful value** `f_element2` (calculated 3.63904): index rounded to 1.54 (3.61 vs 3.64).
- **Doubtful value** `f_element5` (calculated 67.7477): index rounded to 1.54 and weak lens (65.96
  vs 67.7).
