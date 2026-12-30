# Wide-angle lens, 5 elements, 3.11 mm, f/2.24

- lens: US12399348B2/table-3
- source: US12399348B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.11
- f_number: 2.24
- half_field_deg: 46.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group". It has 5
elements and 10 aspheric surfaces. The focal length is 3.11 mm at f/2.24, with a half field of 46.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1018 behind surface 1, as printed in the patent.
- F-number 2.24 (focal length divided by entrance pupil diameter).
- Half field: 46.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8219 | 0.57 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.1939 | 0.24 | air | asphere |
| 3 | 9.9153 | 0.22 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.9792 | 0.0526 | air | asphere |
| 5 | 2.2218 | 0.3793 | 1.55 / 56.1 | element 3, asphere |
| 6 | 5.0646 | 0.4377 | air | asphere |
| 7 | -7.2275 | 0.7629 | 1.55 / 56.1 | element 4, asphere |
| 8 | -0.7098 | 0.1023 | air | asphere |
| 9 | 11.4222 | 0.4 | 1.54 / 55.9 | element 5, asphere |
| 10 | 0.6413 | 0.5039 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.4914 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.6259 | 3.1695E-02 | 5.2247E-01 | -6.4515E+00 | 4.1199E+01 | -1.5695E+02 | 3.603E+02 | -4.8344E+02 | 3.4185E+02 | -9.4647E+01 |
| 2 | -88.6691 | 5.5258E-03 | -7.8543E-01 | 5.8928E+00 | -3.5996E+01 | 1.366E+02 | -3.2507E+02 | 4.7102E+02 | -3.7989E+02 | 1.3104E+02 |
| 3 | -0.6749 | -1.5107E-01 | 4.8949E-02 | -1.8439E+00 | 9.0226E+00 | -2.9302E+01 | 5.9343E+01 | -7.1639E+01 | 4.7712E+01 | -1.3188E+01 |
| 4 | -35.7741 | -1.7599E-01 | 2.9993E-01 | 1.0546E+00 | -9.2579E+00 | 2.8363E+01 | -4.8606E+01 | 4.9473E+01 | -2.8017E+01 | 6.8138E+00 |
| 5 | -1.1801 | -4.7627E-01 | 9.377E-01 | -5.9945E-01 | -2.5891E+00 | 9.054E+00 | -1.4435E+01 | 1.3069E+01 | -6.4565E+00 | 1.3455E+00 |
| 6 | -21.9222 | -1.3589E-01 | -6.2987E-02 | 4.9425E-01 | -1.016E+00 | 1.0833E+00 | -6.4105E-01 | 1.8101E-01 | -1.4069E-02 | 1.4288E-03 |
| 7 | 11.6728 | 3.0001E-02 | -2.6374E-01 | 3.3757E-01 | -1.0978E-01 | -6.0562E-01 | 1.2836E+00 | -1.1774E+00 | 5.2418E-01 | -9.1189E-02 |
| 8 | -5.2796 | -3.9265E-01 | 1.0746E+00 | -2.5939E+00 | 4.0484E+00 | -4.04E+00 | 2.5615E+00 | -9.8709E-01 | 2.0955E-01 | -1.8758E-02 |
| 9 | 16.6558 | -1.1952E-01 | -1.2062E-01 | 1.2062E-01 | 1.087E-01 | -2.5076E-01 | 2.0397E-01 | -9.6226E-02 | 2.8981E-02 | -5.6653E-03 |
| 10 | -4.8346 | -1.1157E-01 | 4.6594E-02 | -1.1441E-02 | 5.4644E-03 | -6.6694E-03 | 4.7905E-03 | -2.0012E-03 | 5.2295E-04 | -8.7114E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.11 | mm | 0.0404 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4 the focal length is 3.104 mm and the rays meet; with
  the printed ones it is 3.076 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
