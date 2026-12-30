# Miniature camera lens, 7 elements, 4.78 mm

- lens: US11740440B2/table-1
- source: US11740440B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.78
- f_number: not given
- half_field_deg: 39.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.78 mm, with a half field
of 39.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.04925 behind surface 3, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 39.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 2.0162 | 0.855 | 1.545 / 56.1 | element 1, asphere |
| 3 | 10.6777 | 0.0985 | air | asphere |
| 4 | 7.8452 | 0.23 | 1.678 / 19.2 | element 2, asphere |
| 5 | 3.9716 | 0.3878 | air | asphere |
| 6 | 23.9301 | 0.4937 | 1.545 / 56.1 | element 3, asphere |
| 7 | 235.6627 | 0.2218 | air | asphere |
| 8 | 19.6028 | 0.295 | 1.667 / 20.4 | element 4, asphere |
| 9 | 11.1858 | 0.3527 | air | asphere |
| 10 | -8.0892 | 0.5458 | 1.545 / 56.1 | element 5, asphere |
| 11 | -1.9589 | 0.03 | air | asphere |
| 12 | -121.1201 | 0.5907 | 1.545 / 56.1 | element 6, asphere |
| 13 | -9.0649 | 0.4014 | air | asphere |
| 14 | -4.4666 | 0.43 | 1.545 / 56.1 | element 7, asphere |
| 15 | 2.4404 | 0.1276 | air | asphere |
| 16 | infinity | 0.11 | 1.519 / 64.2 |  |
| 17 | infinity | 0.7128 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.82765 | 1.1347E-02 | 9.823E-03 | -1.37E-02 | 1.4829E-02 | -8.95E-03 | 2.77E-03 |
| 3 | -28.9884 | -4.024E-02 | 3.5692E-02 | 2.2922E-02 | -9.447E-02 | 1.07839E-01 | -6.454E-02 |
| 4 | 2.051852 | -8.995E-02 | 1.07103E-01 | -4.344E-02 | -4.222E-02 | 7.8781E-02 | -5.385E-02 |
| 5 | -1.62878 | -5.184E-02 | 5.4827E-02 | 4.5928E-02 | -1.8087E-01 | 2.30994E-01 | -1.5137E-01 |
| 6 | 0 | -4.558E-02 | 7.406E-03 | -5.942E-02 | 1.38064E-01 | -2.0373E-01 | 1.66104E-01 |
| 7 | 0 | -7.237E-02 | -4.9E-04 | 6.3973E-02 | -1.5828E-01 | 1.85024E-01 | -1.2747E-01 |
| 8 | -7.50001 | -1.6338E-01 | 1.9482E-02 | 8.91E-02 | -2.0179E-01 | 2.51654E-01 | -1.8675E-01 |
| 9 | -43.3425 | -1.3969E-01 | 5.3322E-02 | -4.409E-02 | 4.6303E-02 | -2.601E-02 | 5.008E-03 |
| 10 | -35.8472 | -4.914E-02 | 7.9451E-02 | -1.2508E-01 | 1.04596E-01 | -4.839E-02 | 1.2091E-02 |
| 11 | -1.50001 | 4.626E-02 | -4.661E-02 | 2.5667E-02 | -1.096E-02 | 4.046E-03 | -9.3E-04 |
| 12 | 7.571482 | 8.7201E-02 | -1.3335E-01 | 9.0564E-02 | -3.912E-02 | 1.0086E-02 | -1.47E-03 |
| 13 | 5.105203 | 8.9544E-02 | -1.134E-01 | 5.9939E-02 | -1.987E-02 | 4.299E-03 | -5.8E-04 |
| 14 | -2.67053 | -3.831E-02 | -5.335E-02 | 4.0182E-02 | -1.152E-02 | 1.781E-03 | -1.6E-04 |
| 15 | -1.23141 | -2E-09 | 4.1768E-02 | -1.029E-02 | 2.055E-03 | -3.3E-04 | 3.77E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.78 | mm | 0.0191 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
