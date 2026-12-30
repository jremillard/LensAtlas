# Miniature camera lens, 4 elements, 2.1 mm, f/2.04

- lens: US8320061B2/table-4
- source: US8320061B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2.04
- half_field_deg: 37.505
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Hon Hai Precision Industry Co., Ltd. from the patent "Lens system having
wide-angle, high resolution, and large aperture". It has 4 elements and 8 aspheric surfaces. The
focal length is 2.1 mm at f/2.04, with a half field of 37.505 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 in front of surface 1.
- F-number 2.04 (focal length divided by entrance pupil diameter).
- Half field: 37.505 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.16 | 0.94 | 1.54 / 56.1 | element 1, asphere |
| 2 | -1.09 | 0.16 | air | asphere |
| 3 | -0.73 | 0.3 | 1.63 / 23.4 | element 2, asphere |
| 4 | -2.81 | 0.05 | air | asphere |
| 5 | -2.09 | 0.65 | 1.53 / 56.0 | element 3, asphere |
| 6 | -0.77 | 0.05 | air | asphere |
| 7 | 1.16 | 0.47 | 1.53 / 56.0 | element 4, asphere |
| 8 | 0.67 | 0.42 | air | asphere |
| 9 | infinity | 0.21 | 1.52 / 58.6 | filter or cover glass |
| 10 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.9528 | 3.37E-02 | -3.378E-01 | 8.674E-01 | -1.1926E+00 |
| 2 | 0 | -1.33E-02 | 2.631E-01 | -2.321E-01 | 1.66E-02 |
| 3 | -0.4449 | 2.34E-02 | 1.0304E+00 | -1.2914E+00 | 8.898E-01 |
| 4 | 5.6025 | -1.24E-01 | 3.135E-01 | -2.691E-01 | 1.051E-01 |
| 5 | 0 | 3.08E-02 | -1.017E-01 | 2.053E-01 | -9.6E-02 |
| 6 | -0.8711 | 2E-01 | -7.37E-02 | 7.45E-02 | -4.3E-03 |
| 7 | -4.5543 | -1.278E-01 | -2.22E-02 | 5.58E-02 | -3.68E-02 |
| 8 | -3.101 | -1.884E-01 | 1.247E-01 | -5.58E-02 | 8.1E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.0528 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.534 for 1.53 / 56.0, 1.544 for 1.54 / 56.1
  the focal length is 2.071 mm and the rays meet; with the printed ones it is 2.103 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
