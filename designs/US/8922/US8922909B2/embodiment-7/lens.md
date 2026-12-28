# Miniature camera lens, 5 elements, 3.68 mm, f/2.2

- lens: US8922909B2/embodiment-7
- source: US8922909B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.68
- f_number: 2.2
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.68 mm at f/2.2, with a
half field of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 2.012 | 0.436 | 1.535 / 55.7 | element 1, asphere |
| 3 | -25.469 | 0.05 | air | asphere |
| 4 | 2.298 | 0.254 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.385 | 0.255 | air | asphere |
| 6 | -76.015 | 0.626 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.521 | 0.462 | air | asphere |
| 8 | -0.639 | 0.274 | 1.632 / 23.4 | element 4, asphere |
| 9 | -1.026 | 0.12 | air | asphere |
| 10 | 1.197 | 0.946 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.654 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.607 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.0985 | -1.1948E-02 | 6.418E-03 | 2.6365E-03 | -1.0066E-01 | 2.0893E-01 | -2.3061E-01 | 7.1642E-02 |
| 3 | -20 | 2.3013E-02 | 3.1108E-02 | -2.4973E-02 | -2.128E-01 | 2.6725E-01 | -2.2442E-01 | 7.2963E-02 |
| 4 | -22.04 | 3.4069E-02 | -3.6851E-02 | -8.1375E-02 | -8.0588E-03 | -5.2836E-02 | 1.7242E-02 | 3.1773E-03 |
| 5 | -6.8049 | 5.6952E-02 | -1.7033E-02 | -4.3544E-01 | 1.5359E+00 | -2.9469E+00 | 2.691E+00 | -9.1639E-01 |
| 6 | 4.9998 | -5.6174E-02 | 1.0565E-04 | 1.3478E-02 | -2.0089E-02 | -3.4103E-02 | 3.0073E-01 | -1.9693E-01 |
| 7 | 3.4239 | 1.7321E-02 | -1.4315E-01 | 4.2555E-01 | -6.7529E-01 | 6.311E-01 | -2.2866E-01 | 2.8E-02 |
| 8 | -3.7767 | -2.4247E-01 | 2.6422E-01 | -4.6064E-02 | -3.9482E-02 | 1.4348E-02 | 2.4177E-02 | -1.6301E-02 |
| 9 | -0.79012 | 1.0547E-01 | 8.7983E-03 | 3.4007E-02 | -2.6062E-03 | -4.9075E-03 | -1.6316E-03 | 7.604E-04 |
| 10 | -11.2 | -1.043E-01 | 5.1734E-02 | -3.0814E-02 | 1.0585E-02 | -1.5848E-03 | 7.8519E-05 | 2.7386E-07 |
| 11 | -8.7374 | -4.9839E-02 | 1.2179E-02 | -3.9452E-03 | 5.7216E-04 | 5.8795E-06 | -1.1856E-05 | 1.0125E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.51 | mm | 0.0281 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.18 | mm | 0.0494 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.78 | mm | 0.0382 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.68 | mm | 0.0294 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.76 | mm | 0.0381 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
