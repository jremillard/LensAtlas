# Miniature camera lens, 6 elements, 4.156 mm, f/2.2

- lens: US10473893B2/table-5
- source: US10473893B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.156
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.156 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.928.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.878 | 0.423 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.234 | 0.049 | air | asphere |
| 3 | 4.685 | 0.224 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 2.736 | 0.424 | air | asphere |
| 5 | 15.467 | 0.655 | 1.7130 / 53.87 | element 3, asphere |
| 6 | -4.438 | 0.342 | air | asphere |
| 7 | -4.252 | 0.301 | 1.9020 / 25.10 | element 4, asphere |
| 8 | -12.256 | 0.282 | air | asphere |
| 9 | 2.657 | 0.57 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -37.855 | 0.965 | air | asphere |
| 11 | -1.412 | 0.237 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -20.943 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.60114 | -3.9356E-04 | -4.9148E-03 | -3.5656E-02 | -3.4599E-03 | 1.0045E-02 | 2.6539E-02 | -3.0189E-02 |
| 2 | -3.9971 | -1.4306E-01 | 1.1188E-01 | -2.8302E-02 | -3.24E-02 | 1.4748E-02 | 1.1616E-02 | -2.5867E-02 |
| 3 | 14.931 | -1.5558E-01 | 1.8201E-01 | -4.6788E-02 | -1.4229E-02 | 9.0666E-03 | 1.8953E-04 | -2.2101E-02 |
| 4 | 4.8184 | -4.4092E-02 | 8.2658E-02 | -4.4055E-02 | 1.1409E-02 | -2.1238E-02 | 4.9258E-02 | -4.4481E-02 |
| 5 | 0 | -4.6689E-02 | -1.1401E-02 | -1.367E-02 | -2.0761E-02 | 2.2927E-02 | -2.5157E-02 | 1.5153E-02 |
| 6 | -7.7064 | -6.5031E-02 | -2.8997E-02 | 2.5247E-03 | 5.0226E-03 | -1.3062E-02 | 8.3634E-03 | -2.1669E-03 |
| 7 | -48.038 | -1.2894E-01 | 7.3348E-02 | -1.2341E-02 | -1.0266E-04 | 2.2515E-03 | -1.3468E-03 | 2.1811E-04 |
| 8 | -110.95 | -1.1902E-01 | 5.9635E-02 | -1.7318E-03 | -2.1627E-03 | -2.4497E-04 | 1.3981E-04 | -7.9994E-06 |
| 9 | -7.0832 | -5.5961E-02 | 4.033E-03 | -1.9698E-03 | -1.171E-03 | 6.8159E-04 | -1.6988E-04 | 9.0801E-06 |
| 10 | 0 | 4.0396E-02 | -3.1741E-02 | 8.9631E-03 | -1.5649E-03 | 1.7645E-04 | -1.5655E-05 | 9.8289E-07 |
| 11 | -1.3667 | 2.18E-02 | -1.5305E-02 | 5.8781E-03 | -9.8388E-04 | 9.0164E-05 | -4.2491E-06 | 4.8983E-08 |
| 12 | -72.702 | 5.1283E-03 | -8.1532E-03 | 2.6966E-03 | -5.0767E-04 | 5.2827E-05 | -2.6902E-06 | 5.1924E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.156 | mm | 0.0166 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
