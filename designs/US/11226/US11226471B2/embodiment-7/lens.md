# Wide-angle lens, 5 elements, 1.92 mm

- lens: US11226471B2/embodiment-7
- source: US11226471B2
- example: Embodiment 7, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.92
- f_number: not given
- half_field_deg: 61.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 1.92 mm, with a half field of 61.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 61.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.9384 | 0.5321 | 1.53 / 55.8 | element 1, asphere |
| 2 | 2.5737 | 0.7389 | air | asphere |
| 3 | infinity | 0.2171 | air | stop in the patent, stop |
| 4 | -395.3285 | 1.4573 | 1.62 / 23.5 | 3 in the patent, element 2, asphere |
| 5 | -2.4371 | 0.0501 | air | 4 in the patent, asphere |
| 6 | 4.1931 | 0.9518 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | 6.6289 | 0.7731 | air | 6 in the patent, asphere |
| 8 | 7.3608 | 0.8933 | 1.62 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | -5.3825 | 0.249 | air | 8 in the patent, asphere |
| 10 | 2.2238 | 0.7093 | 1.53 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | 2.9899 | 0.4751 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.5231 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.1729E-01 | -8.0194E-02 | 4.7404E-02 | -2.0558E-02 | 5.6172E-03 | -8.4995E-04 | 5.3751E-05 |
| 2 | 0 | 1.9808E-01 | -1.3565E-01 | 1.9392E-01 | -1.8434E-01 | 1.1239E-01 | -3.5806E-02 | 4.5041E-03 |
| 4 | 0 | 6.249E-04 | -2.7454E-02 | 3.7529E-02 | -2.9048E-02 | 8.1222E-03 | 2.4475E-04 | -3.1358E-04 |
| 5 | 0 | -5.1646E-03 | -1.6051E-04 | -3.86E-04 | 3.2977E-05 | -6.4042E-04 | 2.8798E-04 | -4.341E-05 |
| 6 | 0 | -8.335E-03 | 6.2359E-03 | -1.3541E-03 | -3.5451E-05 | -7.0651E-06 | 9.1261E-06 | -7.9786E-07 |
| 7 | 0 | -6.5152E-03 | -1.7799E-02 | 1.4323E-02 | -5.159E-03 | 9.28E-04 | -8.4005E-05 | 3.1848E-06 |
| 8 | 0 | 4.6019E-02 | -3.9364E-02 | 1.7688E-02 | -5.5451E-03 | 1.0104E-03 | -8.54E-05 | 1.8279E-06 |
| 9 | 0 | 9.4316E-02 | -1.0497E-01 | 6.3523E-02 | -2.3962E-02 | 5.4211E-03 | -6.6174E-04 | 3.3489E-05 |
| 10 | 0 | 8.2042E-02 | -1.2853E-01 | 6.6088E-02 | -3.1679E-02 | 1.0151E-02 | -1.6932E-03 | 1.104E-04 |
| 11 | 0 | 1.2313E-01 | -9.9572E-02 | 2.3486E-02 | -2.0742E-03 | -5.9214E-05 | 1.7573E-05 | -4.6775E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.92 | mm | 0.00768 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
