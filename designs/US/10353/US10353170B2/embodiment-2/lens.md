# Miniature camera lens, 6 elements, 4.327 mm, f/2.2

- lens: US10353170B2/embodiment-2
- source: US10353170B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.327
- f_number: 2.2
- half_field_deg: 42.02
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.327 mm at f/2.2, with a half field of
42.02 degrees.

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
- Half field: 42.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 2.009 | 0.456 | 1.741 / 52.64 | 1 in the patent, element 1, asphere |
| 3 | 6.748 | 0.05 | air | 2 in the patent, asphere |
| 4 | 7.029 | 0.27 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 3.144 | 0.38 | air | 4 in the patent, asphere |
| 6 | -13.783 | 0.659 | 1.713 / 53.87 | 5 in the patent, element 3, asphere |
| 7 | -4.31 | 0.379 | air | 6 in the patent, asphere |
| 8 | -3.942 | 0.31 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -10.919 | 0.414 | air | 8 in the patent, asphere |
| 10 | 3.094 | 0.563 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -31.586 | 0.755 | air | 10 in the patent, asphere |
| 12 | -1.498 | 0.25 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -8.794 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.14 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.60364 | -2.3016E-03 | -6.6131E-03 | -2.2123E-02 | -3.3976E-03 | -8.7672E-03 | 8.7055E-03 | -7.006E-03 |
| 3 | 6.6353 | -1.323E-01 | 8.551E-02 | -3.3016E-02 | -3.0013E-02 | 9.2586E-03 | 2.7461E-03 | -2.5613E-03 |
| 4 | 30.85 | -1.5084E-01 | 1.945E-01 | -5.5854E-02 | -2.6574E-02 | 9.8872E-03 | 1.2614E-02 | -8.898E-03 |
| 5 | 5.7678 | -2.7061E-02 | 6.9714E-02 | -2.9423E-02 | 1.6989E-02 | -3.4552E-02 | 4.2547E-02 | -1.7323E-02 |
| 6 | 0 | -5.2739E-02 | -1.5544E-02 | -1.0662E-02 | -9.7953E-03 | 3.6249E-02 | -1.9761E-02 | 1.6448E-02 |
| 7 | -23.933 | -6.6395E-02 | -1.4492E-02 | 1.0448E-02 | 6.4139E-03 | -1.3012E-02 | 9.3054E-03 | -1.1911E-03 |
| 8 | -41.587 | -1.2596E-01 | 7.3525E-02 | -1.3336E-02 | -3.3343E-04 | 2.3658E-03 | -1.2856E-03 | 1.3456E-04 |
| 9 | -115.8 | -1.1674E-01 | 5.9722E-02 | -1.4311E-03 | -2.1728E-03 | -3.2763E-04 | 1.1367E-04 | -2.438E-07 |
| 10 | -3.4257 | -6.7376E-02 | 2.4512E-03 | 6.6886E-04 | -1.2013E-03 | 6.3812E-04 | -1.7582E-04 | 1.2725E-05 |
| 11 | 0 | 1.6526E-02 | -2.7755E-02 | 9.0328E-03 | -1.58E-03 | 1.6329E-04 | -1.6998E-05 | 1.2059E-06 |
| 12 | -1.7532 | 2.2083E-02 | -1.5725E-02 | 5.8152E-03 | -9.9043E-04 | 8.9645E-05 | -4.2292E-06 | 8.4331E-08 |
| 13 | -9.2024 | 4.6445E-03 | -8.2939E-03 | 2.6545E-03 | -5.1151E-04 | 5.274E-05 | -2.6533E-06 | 5.9994E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.327 | mm | 0.0173 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.02 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
