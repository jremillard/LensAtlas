# Wide-angle lens, 5 elements, 2.55 mm, f/2.8

- lens: US8792185B2/example-7
- source: US8792185B2
- example: Example 7, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.55
- f_number: 2.8
- half_field_deg: 64.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 5
elements and 6 aspheric surfaces. The focal length is 2.55 mm at f/2.8, with a half field of 64.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 64.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.601 | 0.909 | 1.729 / 54.5 | element 1 |
| 2 | 2.503 | 2.014 | air |  |
| 3 | 5.520 | 3.259 | 1.772 / 49.6 | element 2 |
| 4 | -5.520 | 0.075 | air |  |
| 5 | infinity | 0.74 | air | stop |
| 6 | 5.837 | 0.35 | 1.634 / 23.8 | element 3, asphere |
| 7 | 1.934 | 0.094 | air | asphere |
| 8 | 3.433 | 2.174 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.438 | 0.224 | air | asphere |
| 10 | 2.121 | 0.4 | 1.634 / 23.8 | element 5, asphere |
| 11 | 1.103 | 1.5 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 13 | infinity | 0.858 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 20.509 | -1.2365E-01 | 6.4813E-02 | -9.868E-02 | 8.2141E-02 | -3.4425E-02 | 3.1892E-03 |
| 7 | -8.4668 | 1.2084E-02 | -3.9081E-02 | 2.4403E-02 | -7.7927E-03 | 8.1691E-04 | 0 |
| 8 | 1.8098 | -1.6384E-02 | -7.3673E-03 | 3.5499E-03 | -5.2956E-04 | -2.8953E-21 | 0 |
| 9 | -2.2666 | -5.1669E-04 | -1.5389E-02 | 5.7379E-03 | -4.2488E-04 | -2.6535E-04 | 6.7704E-05 |
| 10 | -12.151 | -3.4387E-02 | 6.8952E-05 | 2.9542E-03 | -8.5209E-04 | 7.9594E-05 | 0 |
| 11 | -4.1697 | -3.8451E-02 | 9.9058E-03 | -1.3905E-03 | 7.5962E-05 | 1.1845E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.55 | mm | 0.0102 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
