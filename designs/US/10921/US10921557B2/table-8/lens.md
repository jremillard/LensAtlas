# Miniature camera lens, 4 elements, 4.24 mm, f/2.2

- lens: US10921557B2/table-8
- source: US10921557B2
- example: Table 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.24
- f_number: 2.2
- half_field_deg: 23.906
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system
of camera lens assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.24 mm at
f/2.2, with a half field of 23.906 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: 0.4466 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 23.906 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2356 | 0.5838 | 1.537 / 56.11 | element 1, asphere |
| 2 | 2.8072 | 0.4938 | air | asphere |
| 3 | 1.8648 | 0.3456 | 1.537 / 56.11 | element 2, asphere |
| 4 | 2.0208 | 0.4173 | air | asphere |
| 5 | -7.8367 | 0.23 | 1.622 / 23.53 | element 3, asphere |
| 6 | 18.1585 | 0.8396 | air | asphere |
| 7 | -3.2282 | 0.3699 | 1.537 / 56.11 | element 4, asphere |
| 8 | -639.0051 | 0.113 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 10 | infinity | 0.377 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2729 | 5.2529E-03 | -1.4774E-02 | 1.2793E-01 | -3.711E-01 | 5.7652E-01 | -4.5218E-01 | 1.4646E-01 |
| 2 | 1 | -2.5755E-03 | 3.4644E-02 | -6.3715E-02 | 6.4658E-02 | 1.1338E-01 | -2.6458E-01 | 1.6906E-01 |
| 3 | 0.1583 | 5.1071E-03 | -2.7331E-02 | 3.3775E-01 | -2.9187E-01 | -1.1049E-01 | 6.1445E-01 | -3.1843E-02 |
| 4 | -1.6793 | -3.8736E-02 | 6.5302E-02 | -2.7468E-01 | 4.7363E-01 | 3.4553E-01 | -1.5035E+00 | 1.1364E+00 |
| 5 | 1 | -5.0813E-01 | -4.0837E-01 | 7.0937E-01 | -3.6356E+00 | 5.7777E+00 | -5.6836E+00 | 1.9258E+00 |
| 6 | -99 | -3.2412E-01 | 1.0694E-01 | -2.9913E-01 | 7.3142E-01 | -6.4339E-01 | 5.2849E-01 | -2.1021E-01 |
| 7 | -31.154 | -3.3189E-01 | 3.7837E-01 | -3.6551E-01 | 1.7376E-01 | -8.8667E-03 | -1.5833E-02 | 3.3429E-03 |
| 8 | -99 | -2.5663E-01 | 2.1153E-01 | -1.4462E-01 | 2.9478E-02 | 2.0314E-02 | -1.3612E-02 | 2.3794E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Table 7 prints the F-number 2.2, the half field 23.906 degrees and an image height of 1.965 mm.
