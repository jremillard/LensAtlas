# Miniature camera lens, 6 elements, 2.93 mm, f/2.35

- lens: US8643957B2/example-8
- source: US8643957B2
- example: Example 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.93
- f_number: 2.35
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
6 elements and 12 aspheric surfaces. The focal length is 2.93 mm at f/2.35, with a half field of 42
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.35 (focal length divided by entrance pupil diameter).
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.935 | 0.408 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.549 | 0.079 | air | asphere |
| 3 | infinity | 0.032 | air | stop |
| 4 | 3.599 | 0.24 | 1.640 / 23.3 | element 2, asphere |
| 5 | 2.482 | 0.143 | air | asphere |
| 6 | 4.233 | 0.541 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.117 | 0.359 | air | asphere |
| 8 | -0.772 | 0.244 | 1.640 / 23.3 | element 4, asphere |
| 9 | -1.392 | 0.05 | air | asphere |
| 10 | 3.172 | 0.944 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.831 | 0.134 | air | asphere |
| 12 | -100.000 | 0.35 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.710 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.212 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.5336 | 1.952E-02 | 2.5589E-01 | -5.6127E-01 | 2.5586E-01 | 9.5445E-01 | -1.181E+00 |
| 2 | -4.6083 | -1.255E-02 | 7.3103E-02 | 3.2193E-01 | -1.6686E+00 | 6.6948E-01 | -3.4243E-01 |
| 4 | -1 | -2.8065E-01 | 4.785E-01 | -9.4055E-01 | 9.0758E-02 | 1.4432E-02 | -1.9141E+00 |
| 5 | -1 | -3.373E-01 | 4.1201E-01 | -3.4226E-01 | -7.1483E-01 | 6.9966E-01 | 1.1117E-01 |
| 6 | -15.15 | -1.5631E-01 | 4.1877E-02 | 3.4525E-02 | -2.3656E-01 | -1.091E-01 | 2.0917E-01 |
| 7 | 0 | -8.8692E-02 | -1.2953E-01 | 1.5957E-02 | -2.702E-02 | -2.7703E-03 | -2.0349E-02 |
| 8 | -1.2683 | 3.1178E-01 | 0 | 1.1143E+00 | -9.4017E-01 | 6.0474E-01 | -1.7233E-01 |
| 9 | -2.1661 | 1.0863E-01 | 0 | 3.252E-01 | -2.4287E-01 | 1.3275E-01 | -3.0624E-02 |
| 10 | -0.23974 | -1.668E-01 | 0 | -9.4849E-02 | 1.4866E-02 | 3.2152E-04 | -3.6862E-04 |
| 11 | -5.1472 | -4.0952E-02 | 0 | 1.0138E-01 | -8.6289E-02 | 2.6164E-02 | -2.4934E-03 |
| 12 | 1 | -1.4364E-01 | 0 | -5.9256E-03 | 5.9978E-04 | 1.9036E-04 | -3.5082E-05 |
| 13 | 0 | 0 | 0 | -6.2916E-03 | 0 | -1.2007E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.93 | mm | 0.0117 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 3.4 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
