# Miniature camera lens, 4 elements, 4.235 mm, f/2.19

- lens: US10921557B2/table-2
- source: US10921557B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.235
- f_number: 2.19
- half_field_deg: 23.929
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system
of camera lens assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.235 mm
at f/2.19, with a half field of 23.929 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: 0.4367 behind surface 1, as printed in the patent.
- F-number 2.19 (focal length divided by entrance pupil diameter).
- Half field: 23.929 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2437 | 0.5885 | 1.537 / 56.11 | element 1, asphere |
| 2 | 2.9347 | 0.4656 | air | asphere |
| 3 | 1.9600 | 0.3478 | 1.537 / 56.11 | element 2, asphere |
| 4 | 2.1089 | 0.4092 | air | asphere |
| 5 | -7.2764 | 0.23 | 1.622 / 23.53 | element 3, asphere |
| 6 | 20.0673 | 0.844 | air | asphere |
| 7 | -6.7138 | 0.3473 | 1.622 / 23.53 | element 4, asphere |
| 8 | 7.8582 | 0.1369 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 10 | infinity | 0.4008 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2834 | 4.2598E-03 | 8.039E-03 | 5.6871E-03 | -5.7764E-02 | 1.3728E-01 | -1.3709E-01 | 5.3122E-02 |
| 2 | 0.986 | -3.7293E-03 | 8.0358E-02 | -3.8353E-01 | 1.0679E+00 | -1.599E+00 | 1.2262E+00 | -3.5924E-01 |
| 3 | 0.4442 | 1.5146E-02 | -4.5397E-02 | 3.4813E-01 | -3.0285E-01 | -1.2592E-01 | 6.3794E-01 | -8.9105E-02 |
| 4 | -0.9566 | -2.9946E-02 | 4.6317E-02 | -2.9061E-01 | 6.0316E-01 | 1.0664E-01 | -1.5035E+00 | 1.1364E+00 |
| 5 | -1.4837 | -4.7103E-01 | -4.2993E-01 | 8.679E-01 | -3.81E+00 | 5.7919E+00 | -5.6836E+00 | 1.9258E+00 |
| 6 | -15.6568 | -3.057E-01 | 1.1354E-01 | -3.1033E-01 | 7.4215E-01 | -6.5304E-01 | 4.8934E-01 | -1.6184E-01 |
| 7 | -86.2082 | -3.267E-01 | 3.3255E-01 | -2.6684E-01 | 6.0235E-02 | 5.4947E-02 | -3.3164E-02 | 5.1649E-03 |
| 8 | -58.6017 | -3.1214E-01 | 3.2685E-01 | -3.1111E-01 | 1.868E-01 | -7.0249E-02 | 1.4816E-02 | -1.3134E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.235 | mm | 0.0169 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.929 deg | 1.965 | mm | 0.0098 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Table 1 prints the F-number 2.19, the half field 23.929 degrees and an image height of 1.965 mm.
