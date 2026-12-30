# Miniature camera lens, 6 elements, 2.22 mm

- lens: US11960059B2/table-4
- source: US11960059B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.22 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.03.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.9953 | 0.24 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.9263 | 0.2813 | air | asphere |
| 3 | 1.2785 | 0.3451 | 1.56 / 41.8 | element 2, asphere |
| 4 | 4.2824 | 0.0907 | air | asphere |
| 5 | infinity | 0.0588 | air | stop |
| 6 | -7.4600 | 0.5912 | 1.55 / 56.1 | element 3, asphere |
| 7 | -1.0589 | 0.03 | air | asphere |
| 8 | -6.0777 | 0.221 | 1.67 / 20.4 | element 4, asphere |
| 9 | 4.2464 | 0.3447 | air | asphere |
| 10 | -1.1996 | 0.7694 | 1.55 / 56.1 | element 5, asphere |
| 11 | -0.8082 | 0.03 | air | asphere |
| 12 | 1.0882 | 0.4547 | 1.55 / 44.5 | element 6, asphere |
| 13 | 0.6749 | 0.6661 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.4816 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A22 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 50 | 4.0985E-02 | -8.505E-02 | 6.3686E-02 | -2.7834E-02 | 7.6291E-03 | -1.2799E-03 | 1.1798E-04 | -4.5047E-06 | 0 |
| 2 | -8.4494 | 1.3791E-01 | -2.8143E-01 | 1.7192E-01 | 6.238E-02 | -1.348E-01 | 6.9921E-02 | -1.5968E-02 | 1.3902E-03 | 0 |
| 3 | 0.2801 | -7.2862E-02 | 2.1828E-01 | -1.8761E+00 | 7.9153E+00 | -1.8042E+01 | 2.4086E+01 | -1.592E+01 | 0 | 0 |
| 4 | 1.3439 | 1.0785E-01 | -8.3729E-01 | 8.9297E+00 | -5.5639E+01 | 2.1203E+02 | -4.6901E+02 | 4.2947E+02 | 0 | 0 |
| 6 | -1.1636 | -1.4586E-01 | -1.0708E-01 | 2.4929E-01 | -1.771E+01 | 1.0438E+02 | -2.6775E+02 | 1.5181E+02 | 0 | 0 |
| 7 | -1.9642 | -2.5366E-01 | 6.8935E-01 | -6.9504E+00 | 3.21E+01 | -8.902E+01 | 1.3034E+02 | -8.2837E+01 | 0 | 0 |
| 8 | 42.8873 | -4.7971E-01 | 1.734E+00 | -9.7005E+00 | 3.3405E+01 | -6.8727E+01 | 7.628E+01 | -3.541E+01 | 0 | 0 |
| 9 | -0.1225 | -3.5939E-01 | 7.7764E-01 | -2.0651E+00 | 3.8785E+00 | -4.6805E+00 | 3.1587E+00 | -8.6644E-01 | 0 | 0 |
| 10 | -4.6295 | 9.4431E-02 | -6.5698E-01 | 2.1304E+00 | -3.2431E+00 | 2.649E+00 | -1.1823E+00 | 2.6966E-01 | -2.4332E-02 | 0 |
| 11 | -1.8709 | 2.5534E-02 | -4.8264E-01 | 1.1129E+00 | -1.5567E+00 | 1.449E+00 | -7.874E-01 | 2.205E-01 | -2.4511E-02 | 0 |
| 12 | -2.2269 | -2.1257E-01 | 9.5714E-02 | -2.6657E-02 | -1.1196E-03 | 3.4205E-03 | -9.9081E-04 | 1.2006E-04 | -5.4698E-06 | 0 |
| 13 | -3.3375 | -5.9761E-02 | -1.378E-02 | 3.2785E-02 | -2.1475E-02 | 7.7683E-03 | -1.6968E-03 | 2.2069E-04 | -1.5632E-05 | 4.6199E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.22 | mm | 0.0376 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.53 / 55.8,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4 the focal length is 2.215 mm and the rays meet; with
  the printed ones it is 2.189 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
