# Miniature camera lens, 5 elements, 3.19 mm, f/2.24

- lens: US12399348B2/table-17
- source: US12399348B2
- example: Table 17, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.19
- f_number: 2.24
- half_field_deg: 43.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.19 mm at f/2.24, with a half field of
43.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1094 behind surface 1, as printed in the patent.
- F-number 2.24 (focal length divided by entrance pupil diameter).
- Half field: 43.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6826 | 0.546 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.4064 | 0.2698 | air | asphere |
| 3 | -13.6268 | 0.2249 | 1.67 / 20.4 | element 2, asphere |
| 4 | 5.2019 | 0.1 | air | asphere |
| 5 | 3.6991 | 0.3256 | 1.55 / 56.1 | element 3, asphere |
| 6 | 93.9505 | 0.5036 | air | asphere |
| 7 | -4.5769 | 0.6757 | 1.55 / 56.1 | element 4, asphere |
| 8 | -0.6713 | 0.1 | air | asphere |
| 9 | 10.7535 | 0.387 | 1.54 / 55.9 | element 5, asphere |
| 10 | 0.6205 | 0.5193 | air | asphere |
| 11 | infinity | 0.2276 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.5206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.5667 | 6.8084E-02 | 7.1022E-02 | -9.4396E-01 | 6.7687E+00 | -3.1966E+01 | 9.8158E+01 | -1.8809E+02 | 2.0262E+02 | -9.3404E+01 |
| 2 | -15.9416 | -3.3759E-02 | 7.7038E-03 | -9.9214E-01 | 6.1301E+00 | -2.5509E+01 | 6.3793E+01 | -9.5216E+01 | 7.6771E+01 | -2.568E+01 |
| 3 | 99 | -2.0093E-01 | 2.1389E-01 | -5.5945E-01 | -4.4035E+00 | 3.0133E+01 | -9.2043E+01 | 1.5524E+02 | -1.4162E+02 | 5.4495E+01 |
| 4 | -63.1108 | -2.3938E-01 | 7.867E-01 | -2.1157E+00 | 3.259E+00 | -2.1523E+00 | -1.7367E+00 | 4.793E+00 | -3.8038E+00 | 1.1035E+00 |
| 5 | -0.6643 | -3.3306E-01 | 7.714E-01 | -1.7405E+00 | 3.5792E+00 | -6.0506E+00 | 7.3737E+00 | -5.8742E+00 | 2.7262E+00 | -5.603E-01 |
| 6 | -99 | -1.6684E-01 | 1.0001E-01 | -1.4939E-01 | 4.2064E-01 | -1.0113E+00 | 1.5348E+00 | -1.4263E+00 | 7.4535E-01 | -1.6197E-01 |
| 7 | 2.7092 | -4.7382E-02 | -1.0232E-01 | 1.8203E-01 | -2.4939E-01 | 4.4051E-02 | 3.2655E-01 | -4.1048E-01 | 2.0207E-01 | -3.6626E-02 |
| 8 | -4.3735 | -3.0917E-01 | 6.0939E-01 | -1.2672E+00 | 1.8948E+00 | -1.9447E+00 | 1.3064E+00 | -5.3185E-01 | 1.1771E-01 | -1.0852E-02 |
| 9 | 12.4168 | -1.2445E-01 | 9.0584E-03 | 4.3006E-02 | -3.3466E-02 | 1.314E-02 | -3.0356E-03 | 4.1396E-04 | -3.0815E-05 | 9.6487E-07 |
| 10 | -5.0126 | -9.5126E-02 | 4.9955E-02 | -2.0693E-02 | 6.0659E-03 | -1.269E-03 | 1.8356E-04 | -1.7554E-05 | 1.0277E-06 | -2.8615E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.19 | mm | 0.0456 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1 the focal length is 3.187 mm and the rays meet; with the printed ones it is
  3.151 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
