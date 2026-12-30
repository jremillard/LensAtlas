# Miniature camera lens, 4 elements, 4.24 mm, f/2.4

- lens: US8817389B2/example-4
- source: US8817389B2
- example: Example 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2.4
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical lens assembly for
image taking". It has 4 elements and 8 aspheric surfaces. The focal length is 4.24 mm at f/2.4, with
a half field of 33.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 33.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.477 | 0.564 | 1.544 / 55.9 | element 1, asphere |
| 2 | 12.628 | -0.025 | air | asphere |
| 3 | infinity | 0.101 | air | stop |
| 4 | -16.191 | 0.23 | 1.650 / 21.4 | element 2, asphere |
| 5 | 9.639 | 0.887 | air | asphere |
| 6 | -1.278 | 0.503 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.915 | 0.05 | air | asphere |
| 8 | -16.008 | 0.996 | 1.535 / 56.3 | element 4, asphere |
| 9 | 2.174 | 0.8 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 11 | infinity | 0.499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.396 | -1.0349E-03 | -3.3372E-02 | 2.9815E-02 | -1.1699E-01 | 1.6869E-02 | 0 | 0 |
| 2 | -1 | -1.5629E-01 | 6.1381E-02 | 1.4497E-04 | -8.2061E-02 | 3.4773E-02 | 0 | 0 |
| 4 | -1 | -1.2051E-02 | 2.4071E-01 | -1.7614E-01 | 8.5465E-02 | 1.7518E-02 | 0 | 0 |
| 5 | -10 | 1.4376E-01 | 2.2513E-01 | -2.094E-01 | 1.6181E-01 | 1.1102E-02 | 0 | 0 |
| 6 | -1.2732 | -5.4571E-02 | -1.4167E-01 | 4.3308E-01 | -5.1869E-01 | 5.0188E-01 | -3.4547E-01 | 1.099E-01 |
| 7 | -2.4919 | -1.3836E-01 | 3.2188E-02 | 2.9626E-02 | 2.2476E-02 | -8.8402E-03 | -1.0509E-02 | 4.6847E-03 |
| 8 | 0 | -3.6118E-02 | 8.926E-03 | -2.7124E-04 | -1.7875E-03 | -2.0505E-04 | 2.157E-04 | 2.5326E-06 |
| 9 | -14.828 | -5.8863E-02 | 2.1901E-02 | -7.648E+00 | 1.4801E-03 | -1.425E-04 | -7.503E-07 | 7.7316E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
