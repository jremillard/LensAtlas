# Miniature camera lens, 6 elements, 4.25 mm

- lens: US11493731B2/table-7
- source: US11493731B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.25 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4067 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6761 | 0.6591 | 1.55 / 56.1 | element 1, asphere |
| 2 | 8.8325 | 0.04 | air | asphere |
| 3 | 3.5586 | 0.2313 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.1739 | 0.1114 | air | asphere |
| 5 | 10.2148 | 0.4087 | 1.55 / 56.1 | element 3, asphere |
| 6 | -11.4757 | 0.3106 | air | asphere |
| 7 | -6.1610 | 0.3056 | 1.67 / 20.4 | element 4, asphere |
| 8 | -10.3352 | 0.3254 | air | asphere |
| 9 | -2.3762 | 0.4509 | 1.65 / 23.5 | element 5, asphere |
| 10 | -1.5860 | 0.8974 | air | asphere |
| 11 | -2.5757 | 0.3355 | 1.54 / 55.7 | element 6, asphere |
| 12 | 8.1850 | 0.135 | air | asphere |
| 13 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.4191 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -4.44e-08 | -3.7669E-03 | 3.4483E-02 | -1.5494E-01 | 4.5018E-01 | -8.1869E-01 | 9.373E-01 | -6.5297E-01 | 2.5311E-01 | -4.1865E-02 |
| 2 | -2.59e-08 | -4.0305E-02 | 3.2141E-01 | -1.0148E+00 | 2.2212E+00 | -3.3512E+00 | 3.452E+00 | -2.328E+00 | 9.3698E-01 | -1.7179E-01 |
| 3 | -3.78e-07 | -1.2807E-01 | 3.8777E-01 | -1.2449E+00 | 2.7981E+00 | -4.4043E+00 | 4.6579E+00 | -3.1263E+00 | 1.2085E+00 | -2.0656E-01 |
| 4 | 5.104e-07 | -9.9363E-02 | 1.2451E-01 | -1.3488E-01 | -4.6594E-01 | 2.3616E+00 | -4.8466E+00 | 5.5083E+00 | -3.3759E+00 | 8.6361E-01 |
| 5 | 98.9997 | 7.5589E-03 | 1.4372E-01 | -5.4992E-01 | 2.0099E+00 | -4.5202E+00 | 6.5472E+00 | -5.8343E+00 | 2.893E+00 | -6.1942E-01 |
| 6 | -98.9954 | -2.0192E-03 | -8.0106E-02 | 7.7614E-01 | -2.9608E+00 | 7.1739E+00 | -1.076E+01 | 9.7178E+00 | -4.7666E+00 | 9.545E-01 |
| 7 | 27.975 | -1.8873E-01 | 3.6031E-01 | -2.3627E+00 | 8.9388E+00 | -2.1829E+01 | 3.4288E+01 | -3.35E+01 | 1.8558E+01 | -4.4585E+00 |
| 8 | 78.8237 | -1.4275E-01 | 9.5201E-02 | -4.3489E-01 | 8.8026E-01 | -1.1293E+00 | 9.1131E-01 | -3.5962E-01 | 5.432E-03 | 3.1792E-02 |
| 9 | 2.5588 | -8.8243E-03 | 9.4781E-02 | -4.2792E-01 | 1.0262E+00 | -1.7588E+00 | 1.9403E+00 | -1.2347E+00 | 4.081E-01 | -5.4172E-02 |
| 10 | -0.9157 | 4.4766E-02 | -7.1045E-02 | 2.2591E-01 | -4.1177E-01 | 4.3232E-01 | -2.6146E-01 | 9.014E-02 | -1.6514E-02 | 1.2477E-03 |
| 11 | -9.3556 | -1.6068E-02 | -2.7206E-02 | 1.6897E-02 | -3.9929E-03 | 4.6976E-04 | -2.4081E-05 | -2.5006E-07 | 7.9255E-08 | -2.4254E-09 |
| 12 | -87.1679 | 2.9703E-02 | -5.1703E-02 | 2.9856E-02 | -1.0659E-02 | 2.4681E-03 | -3.7056E-04 | 3.4643E-05 | -1.8209E-06 | 4.0903E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.0678 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.669 for 1.67 / 20.4 the focal length is 4.249 mm
  and the rays meet; with the printed ones it is 4.19 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
