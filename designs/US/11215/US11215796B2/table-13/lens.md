# Miniature camera lens, 5 elements, 3.72 mm

- lens: US11215796B2/table-13
- source: US11215796B2
- example: Table 13, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.72
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly comprising five lenses of +−++− refractive powers". It has 5 elements and 10 aspheric
surfaces. The focal length is 3.72 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3912 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4443 | 0.5653 | 1.5 / 81.6 | element 1, asphere |
| 2 | 6.4718 | 0.1852 | air | asphere |
| 3 | 5.1691 | 0.21 | 1.82 / 24.1 | element 2, asphere |
| 4 | 3.0193 | 0.3867 | air | asphere |
| 5 | 150 | 0.5931 | 1.54 / 56.1 | element 3, asphere |
| 6 | -8.0397 | 0.4811 | air | asphere |
| 7 | 8.1429 | 0.6271 | 1.54 / 56.1 | element 4, asphere |
| 8 | -3.5814 | 0.4381 | air | asphere |
| 9 | 2.9821 | 0.24 | 1.54 / 55.7 | element 5, asphere |
| 10 | 0.8923 | 0.3688 | air | asphere |
| 11 | infinity | 0.1122 | 1.52 / 64.2 |  |
| 12 | infinity | 0.2423 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0995 | 1.1517E-02 | -7.17E-02 | 5.36E-01 | -2.1149E+00 | 5.0415E+00 | -7.353E+00 | 6.4115E+00 |
| 2 | 39.9228 | -5.4133E-02 | -6.1344E-02 | 5.0119E-01 | -1.6703E+00 | 2.8425E+00 | -2.1491E+00 | -3.4692E-01 |
| 3 | 26.1725 | -1.2584E-01 | 1.1069E-01 | -1.1515E-01 | 3.3286E-01 | -7.7488E-01 | 8.3624E-01 | -3.5911E-01 |
| 4 | 6.5111 | -9.4627E-02 | 1.6086E-01 | -2.7742E-01 | 8.0538E-01 | -1.4153E+00 | 1.2834E+00 | -4.4002E-01 |
| 5 | -99 | -8.038E-02 | -4.1891E-02 | 2.6874E-01 | -9.8263E-01 | 2.0921E+00 | -2.7678E+00 | 2.23E+00 |
| 6 | 26.3236 | -7.7881E-02 | -6.3987E-02 | 2.2707E-01 | -5.7262E-01 | 9.279E-01 | -9.696E-01 | 6.2939E-01 |
| 7 | -7.1667 | -4.6252E-03 | -9.2852E-02 | 9.0449E-02 | -6.5607E-02 | 4.0098E-03 | 2.9192E-02 | -2.2509E-02 |
| 8 | 0.0041 | 5.1992E-02 | -8.1906E-02 | 5.7156E-02 | -2.6509E-02 | 3.2497E-03 | 3.4838E-03 | -1.7414E-03 |
| 9 | -99 | -5.7241E-01 | 4.5945E-01 | -2.4903E-01 | 1.0192E-01 | -2.903E-02 | 5.4033E-03 | -6.2294E-04 |
| 10 | -6.9338 | -2.2486E-01 | 1.7027E-01 | -8.529E-02 | 2.9213E-02 | -6.754E-03 | 1.0159E-03 | -9.4529E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -3.0634E+00 | 6.1481E-01 |
| 2 | 1.5555E+00 | -6.9625E-01 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | -1.0117E+00 | 2.0946E-01 |
| 6 | -2.3103E-01 | 3.6912E-02 |
| 7 | 7.2355E-03 | -8.6663E-04 |
| 8 | 3.1173E-04 | -2.0035E-05 |
| 9 | 4.0367E-05 | -1.1255E-06 |
| 10 | 4.9498E-06 | -1.1229E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.72 | mm | 0.0149 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
