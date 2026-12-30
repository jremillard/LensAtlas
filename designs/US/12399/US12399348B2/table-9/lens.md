# Miniature camera lens, 5 elements, 3.12 mm, f/2.33

- lens: US12399348B2/table-9
- source: US12399348B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.12
- f_number: 2.33
- half_field_deg: 43.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.12 mm at f/2.33, with a half field of
43.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1118 behind surface 1, as printed in the patent.
- F-number 2.33 (focal length divided by entrance pupil diameter).
- Half field: 43.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6382 | 0.5429 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.2734 | 0.2729 | air | asphere |
| 3 | 22.9364 | 0.2277 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.3102 | 0.0504 | air | asphere |
| 5 | 2.7651 | 0.419 | 1.55 / 56.1 | element 3, asphere |
| 6 | 7.7783 | 0.3761 | air | asphere |
| 7 | -10.7658 | 0.7902 | 1.55 / 56.1 | element 4, asphere |
| 8 | -0.7224 | 0.0996 | air | asphere |
| 9 | 11.1402 | 0.4007 | 1.54 / 55.9 | element 5, asphere |
| 10 | 0.6480 | 0.5051 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.4944 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.011 | 5.821E-02 | -1.2133E-01 | 1.8615E+00 | -1.6409E+01 | 8.2815E+01 | -2.4954E+02 | 4.4218E+02 | -4.2546E+02 | 1.7156E+02 |
| 2 | -24.3347 | -2.8978E-03 | -3.781E-01 | 2.6847E+00 | -1.6616E+01 | 6.174E+01 | -1.4399E+02 | 2.0429E+02 | -1.6159E+02 | 5.4989E+01 |
| 3 | 53.1732 | -2.1669E-01 | 6.6102E-01 | -5.8092E+00 | 2.603E+01 | -7.7379E+01 | 1.4874E+02 | -1.7935E+02 | 1.2404E+02 | -3.7011E+01 |
| 4 | -53.1243 | -1.9807E-01 | 4.9007E-01 | -3.314E-01 | -3.3607E+00 | 1.3101E+01 | -2.3571E+01 | 2.3725E+01 | -1.2794E+01 | 2.8942E+00 |
| 5 | -0.2579 | -4.6177E-01 | 9.7275E-01 | -1.1317E+00 | 9.0917E-03 | 2.283E+00 | -3.865E+00 | 3.1857E+00 | -1.3714E+00 | 2.4728E-01 |
| 6 | -80.3934 | -1.4094E-01 | -5.1471E-02 | 4.0703E-01 | -7.0451E-01 | 5.9805E-01 | -2.7593E-01 | 9.4117E-02 | -5.0913E-02 | 1.7741E-02 |
| 7 | 30.8484 | -2.0486E-02 | -8.3363E-02 | -1.8872E-01 | 6.7468E-01 | -9.9431E-01 | 9.3449E-01 | -5.9237E-01 | 2.2262E-01 | -3.5727E-02 |
| 8 | -4.9497 | -2.947E-01 | 6.1506E-01 | -1.3361E+00 | 1.8737E+00 | -1.6596E+00 | 9.3945E-01 | -3.2547E-01 | 6.2288E-02 | -5.0271E-03 |
| 9 | 17.2695 | -1.0645E-01 | -2.13E-01 | 3.4154E-01 | -1.8433E-01 | -9.3797E-04 | 5.8784E-02 | -3.7555E-02 | 1.2537E-02 | -2.5383E-03 |
| 10 | -4.7244 | -1.0963E-01 | 2.8183E-02 | 2.5745E-02 | -3.1543E-02 | 1.5572E-02 | -3.9964E-03 | 3.7302E-04 | 7.8562E-05 | -3.0105E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.12 | mm | 0.0459 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1 the focal length is 3.115 mm and the rays meet; with the printed ones it is
  3.081 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
