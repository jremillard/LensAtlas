# Miniature camera lens, 4 elements, 2.618 mm, f/2.1

- lens: US10775589B2/table-2
- source: US10775589B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.618
- f_number: 2.1
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.618 mm at f/2.1, with a half field of
42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.013 behind surface 1, as printed in the patent.
- F-number 2.1 (focal length divided by entrance pupil diameter).
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.133 | 0.68 | 1.54 / 56.12 | element 1, asphere |
| 2 | -2.040 | 0.029 | air | asphere |
| 3 | 3.407 | 0.311 | 1.64 / 22.41 | element 2, asphere |
| 4 | 1.532 | 0.491 | air | asphere |
| 5 | -1.923 | 0.597 | 1.54 / 56.12 | element 3, asphere |
| 6 | -0.817 | 0.065 | air | asphere |
| 7 | 1.360 | 0.402 | 1.54 / 56.12 | element 4, asphere |
| 8 | 0.633 | 0.5 | air | asphere |
| 9 | infinity | 0.21 | 1.52 / 64.17 | filter or cover glass |
| 10 | infinity | 0.514 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -136.51 | 2.8301E-01 | -6.4209E-01 | -3.1114E+00 | 1.1973E+01 | 3.2112E+00 | -6.5753E+01 | 7.406E+01 |
| 2 | -4.244 | -4.1972E-01 | 8.1231E-01 | -5.7263E-01 | -2.144E+00 | 5.0182E+00 | -3.5534E+00 | 5.3833E-01 |
| 3 | -190.89 | 3.4425E-02 | -5.4402E-01 | 1.8413E+00 | -1.9315E+00 | -8.2833E-01 | 3.2918E+00 | -1.7737E+00 |
| 4 | 0.19372 | -1.3747E-01 | -7.9812E-02 | 4.342E-01 | -5.1821E-01 | -3.1919E-01 | 1.174E+00 | -5.9153E-01 |
| 5 | -10.383 | 2.8293E-02 | -3.0335E-02 | -2.2678E-01 | 3.7445E-01 | 2.9344E-02 | -6.3678E-01 | 4.7308E-01 |
| 6 | -0.80712 | 3.569E-01 | -4.6833E-01 | 5.263E-01 | -3.7032E-01 | 9.4749E-02 | 2.4177E-02 | 6.4828E-03 |
| 7 | -10.826 | -1.6207E-01 | -4.2215E-02 | 1.4934E-01 | -1.5957E-01 | 9.4498E-02 | -2.8179E-02 | 3.3086E-03 |
| 8 | -3.9435 | -1.8915E-01 | 1.2099E-01 | -6.3003E-02 | 2.0335E-02 | -3.738E-03 | 3.355E-04 | -9.5155E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.618 | mm | 0.0372 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.17, 1.544 for 1.54 / 56.12
  the focal length is 2.62 mm and the rays meet; with the printed ones it is 2.653 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
