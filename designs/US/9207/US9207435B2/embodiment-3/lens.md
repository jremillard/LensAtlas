# Miniature camera lens, 5 elements, 4.38 mm, f/2.2

- lens: US9207435B2/embodiment-3
- source: US9207435B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.38
- f_number: 2.2
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length is
4.38 mm at f/2.2, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.34 | air | stop |
| 2 | 1.477 | 0.641 | 1.565 / 56.5 | element 1, asphere |
| 3 | 4.261 | 0.068 | air | asphere |
| 4 | 88.658 | 0.298 | 1.64 / 23.3 | element 2, asphere |
| 5 | 9.933 | 0.454 | air | asphere |
| 6 | 15.519 | 0.277 | 1.64 / 23.3 | element 3, asphere |
| 7 | 19.096 | 0.614 | air | asphere |
| 8 | -9.343 | 0.454 | 1.64 / 23.3 | element 4, asphere |
| 9 | 31.023 | 0.07 | air | asphere |
| 10 | 2.114 | 0.96 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.791 | 0.467 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.405 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.020278 | -1.4081E-02 | 4.9139E-02 | -1.3212E-01 | 1.3728E-01 | -6.0392E-02 | -1.5846E-02 | 0 |
| 3 | -1 | -7.7574E-02 | -1.6275E-01 | 3.9487E-01 | -5.4528E-01 | 3.8516E-01 | -1.1345E-01 | 0 |
| 4 | -30 | -7.7381E-02 | 2.2018E-02 | 2.6434E-01 | -4.5453E-01 | 3.6349E-01 | -1.0088E-01 | 0 |
| 5 | -21.697 | 1.3829E-02 | 1.3812E-01 | 2.2852E-02 | -7.8202E-03 | -5.5523E-02 | 8.8655E-02 | 0 |
| 6 | -27.593 | -1.1412E-01 | -1.2949E-01 | -3.7855E-02 | 8.0308E-01 | -1.6451E+00 | 1.3638E+00 | -4.1265E-01 |
| 7 | -30 | -1.039E-01 | -6.9892E-03 | -2.9606E-01 | 7.4589E-01 | -8.3227E-01 | 4.4668E-01 | -9.0324E-02 |
| 8 | -29.883 | 2.1898E-01 | -3.4318E-01 | 2.6654E-01 | -1.5062E-01 | 4.7942E-02 | -8.104E-03 | 7.6076E-04 |
| 9 | -1 | 8.0897E-02 | -8.9792E-02 | 4.0883E-02 | -1.4707E-02 | 3.8281E-03 | -5.6234E-04 | 3.4025E-05 |
| 10 | -2.4083 | -2.4569E-01 | 1.1766E-01 | -3.4367E-02 | 6.5144E-03 | -7.6579E-04 | 5.0754E-05 | -1.457E-06 |
| 11 | -3.9058 | -1.189E-01 | 5.1263E-02 | -1.8462E-02 | 4.3844E-03 | -6.1857E-04 | 4.6043E-05 | -1.3743E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.38 | mm | 0.0175 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.51 | mm | 0.14 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 125.72 | mm | 1.01 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.17 | mm | 0.0894 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 459.15 | mm | 3.67 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
