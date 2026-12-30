# Miniature camera lens, 6 elements, 4.25 mm

- lens: US11493731B2/table-10
- source: US11493731B2
- example: Table 10, TABLE-US-00010 in text.md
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
- Stop: 0.4309 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7322 | 0.6471 | 1.55 / 56.1 | element 1, asphere |
| 2 | 10.1539 | 0.04 | air | asphere |
| 3 | 2.7309 | 0.23 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.8410 | 0.1482 | air | asphere |
| 5 | 9.9958 | 0.4215 | 1.55 / 56.1 | element 3, asphere |
| 6 | -11.7282 | 0.3194 | air | asphere |
| 7 | -6.2475 | 0.3 | 1.67 / 20.4 | element 4, asphere |
| 8 | -10.2976 | 0.3064 | air | asphere |
| 9 | -2.3927 | 0.4673 | 1.65 / 23.5 | element 5, asphere |
| 10 | -1.5855 | 0.8667 | air | asphere |
| 11 | -2.7736 | 0.3 | 1.54 / 55.7 | element 6, asphere |
| 12 | 5.5232 | 0.1226 | air | asphere |
| 13 | infinity | 0.356 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.405 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -4.44e-08 | -9.5799E-03 | 4.8867E-02 | -2.0451E-01 | 5.1101E-01 | -7.9891E-01 | 7.8524E-01 | -4.7011E-01 | 1.5611E-01 | -2.1905E-02 |
| 2 | -2.59e-08 | -2.9321E-02 | 2.3662E-01 | -5.7242E-01 | 7.4796E-01 | -3.1344E-01 | -5.1668E-01 | 8.7356E-01 | -5.2438E-01 | 1.1867E-01 |
| 3 | -3.78e-07 | -1.0816E-01 | 3.3969E-01 | -1.0022E+00 | 2.1697E+00 | -3.5562E+00 | 4.0786E+00 | -3.0649E+00 | 1.3627E+00 | -2.6946E-01 |
| 4 | 5.104e-07 | -7.8614E-02 | -1.1441E-02 | 9.5797E-01 | -4.808E+00 | 1.2884E+01 | -2.0351E+01 | 1.8809E+01 | -9.4553E+00 | 2.005E+00 |
| 5 | 98.9997 | 3.9832E-05 | 2.4171E-01 | -1.4573E+00 | 7.0636E+00 | -2.0577E+01 | 3.7523E+01 | -4.1417E+01 | 2.5092E+01 | -6.3944E+00 |
| 6 | -98.9954 | -7.9546E-03 | -1.6541E-01 | 1.4232E+00 | -6.1472E+00 | 1.7006E+01 | -2.9863E+01 | 3.2287E+01 | -1.9536E+01 | 5.0395E+00 |
| 7 | 22.814 | -1.8636E-01 | 3.5528E-01 | -2.4601E+00 | 9.9147E+00 | -2.567E+01 | 4.2472E+01 | -4.3426E+01 | 2.499E+01 | -6.2072E+00 |
| 8 | 78.8237 | -1.4193E-01 | 1.4982E-01 | -7.3408E-01 | 1.8414E+00 | -2.9617E+00 | 2.9871E+00 | -1.6994E+00 | 4.3521E-01 | -1.5054E-02 |
| 9 | 2.5168 | 8.9171E-03 | -2.2019E-02 | 1.4448E-01 | -7.907E-01 | 1.833E+00 | -2.4805E+00 | 2.0483E+00 | -9.3725E-01 | 1.7926E-01 |
| 10 | -0.9037 | 4.981E-02 | -6.3412E-02 | 1.7664E-01 | -3.1004E-01 | 3.118E-01 | -1.7727E-01 | 5.6175E-02 | -9.1966E-03 | 5.9689E-04 |
| 11 | -8.3061 | -3.1055E-02 | 2.6237E-03 | -6.1987E-03 | 5.7458E-03 | -2.0034E-03 | 3.655E-04 | -3.7594E-05 | 2.0773E-06 | -4.8134E-08 |
| 12 | -73.777 | 9.4701E-03 | -3.4507E-02 | 2.3226E-02 | -9.8208E-03 | 2.6893E-03 | -4.7669E-04 | 5.2565E-05 | -3.261E-06 | 8.6735E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.069 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.669 for 1.67 / 20.4 the focal length is 4.249 mm
  and the rays meet; with the printed ones it is 4.189 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
