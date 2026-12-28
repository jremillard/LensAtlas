# Miniature camera lens, 5 elements, 3.56 mm, f/2.4

- lens: US9201217B2/embodiment-8
- source: US9201217B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2.4
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Imaging optical lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.56 mm at f/2.4, with a half field
of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.21 | air | stop |
| 2 | 1.428 | 0.5 | 1.535 / 55.7 | element 1, asphere |
| 3 | 8.1 | 0.13 | air | asphere |
| 4 | 22.0009 | 0.28 | 1.633 / 23.6 | element 2, asphere |
| 5 | 2.8724 | 0.23 | air | asphere |
| 6 | 6.0884 | 0.65 | 1.535 / 55.7 | element 3, asphere |
| 7 | 63.8977 | 0.35 | air | asphere |
| 8 | 230.3037 | 0.73 | 1.546 / 55.9 | element 4, asphere |
| 9 | -0.9539 | 0.38 | air | asphere |
| 10 | -0.541 | 0.43 | 1.535 / 55.7 | element 5, asphere |
| 11 | -1.9645 | 0.1 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64 |  |
| 13 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.6578 | 3.4524E-02 | 1.2926E-02 | -3.0806E-02 | 1.0897E-01 | -1.3582E-01 | -4.9099E-02 | 0 |
| 3 | 89.8228 | -1.3497E-01 | 2.5492E-01 | -6.9803E-01 | 6.5039E-01 | -1.8459E-01 | -3.8896E-01 | 0 |
| 4 | 16.1643 | -2.012E-01 | 4.7034E-01 | -6.7234E-01 | 2.9515E-01 | 9.5841E-03 | -3.3782E-02 | 0 |
| 5 | -34.651 | 1.1854E-02 | 2.8866E-01 | -3.7545E-01 | 4.0131E-01 | -3.333E-01 | 2.061E-01 | 0 |
| 6 | 29.366 | -2.0762E-01 | 4.5025E-02 | 2.6059E-01 | -1.1118E+00 | 1.588E+00 | -9.4841E-01 | 0 |
| 7 | 90 | -2.2209E-01 | 6.6131E-02 | -6.6752E-02 | -1.2553E-01 | 1.8342E-01 | -7.9074E-02 | 0 |
| 8 | 89.8223 | -2.9862E-01 | -5.4218E-02 | 1.898E-01 | -1.7956E-01 | -1.8929E-01 | 3.259E-01 | -1.048182E-01 |
| 9 | -0.9702 | -1.1164E-02 | 7.0349E-02 | -5.8148E-02 | 1.0637E-02 | 3.1064E-03 | 2.1374E-03 | -7.4056E-04 |
| 10 | -1.8531 | 3.2119E-01 | -1.3691E-01 | -9.7937E-02 | 1.0251E-01 | -5.3705E-03 | -2.8438E-02 | 1.2359E-02 |
| 11 | -23.1035 | 2.2841E-01 | -1.7178E-01 | 5.9291E-02 | -9.8722E-03 | 2.2058E-04 | 1.6236E-04 | -2.1011E-05 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | -1.5646E-03 |
| 11 | 8.03E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.1467 | mm | 0.0252 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.1839 | mm | 0.0415 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.473 | mm | 0.0998 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.7358 | mm | 0.0139 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.5373 | mm | 0.0123 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -5.24894): printed fe2 does not follow from the
  printed radii and index 1.633 (table gives -5.249; an index near 1.641 would fit).
- **Doubtful value** `f_element5` (calculated -1.55974): printed fe5 does not follow from the
  printed radii, thickness and index (table gives -1.560).
