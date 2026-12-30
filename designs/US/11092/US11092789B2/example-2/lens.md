# Miniature camera lens, 7 elements, 6 to 9 mm

- lens: US11092789B2/example-2
- source: US11092789B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6 to 9
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 13 aspheric surfaces. The focal length is 6 to 9 mm. The table gives
2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 6 | not given | not given | 1.6378 | 1.6826 | 0.8 |
| 2 | 9 | not given | not given | 0.2 | 0.9104 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.32 | 1.6349 / 23.9 |  |
| 2 | infinity | 2.32 | 1.6349 / 23.9 |  |
| 3 | infinity | 0.7 | air |  |
| 4 | 800.25 | 0.8312 | 1.6349 / 23.9 | element 1, asphere |
| 5 | -18.64867 | 0.25 | air | asphere |
| 6 | 4.110698 | 0.8 | 1.5311 / 55.7 | element 2, asphere |
| 7 | 1.91775 | 0.3725 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | 2.40281 | 1 | 1.5311 / 55.7 | element 3, asphere |
| 10 | -5.54501 | 0.1958 | air | asphere |
| 11 | -3.570563 | 0.7043 | 1.66 / 20.4 | element 4, asphere |
| 12 | -8.791745 | 0.12 | air | asphere |
| 13 | 15.54871 | 0.5283 | 1.5311 / 55.7 | element 5, asphere |
| 14 | -10.30075 | d14 | air | asphere |
| 15 | -3.953767 | 1.2805 | 1.66 / 20.4 | element 6, asphere |
| 16 | -3.767758 | 0.4127 | air | asphere |
| 17 | 11.06313 | 0.5 | 1.5311 / 55.7 | element 7, asphere |
| 18 | 2.442708 | d18 | air |  |
| 19 | infinity | 0.21 | 1.5167 / 64.1 |  |
| 20 | infinity | 0.339993 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -99 | 1.187846E-02 | -2.6743E-03 | 9.3406E-04 | -1.16E-04 | -2.38E-06 | 3.28E-06 | -2.56E-07 |
| 5 | 0 | 1.351841E-02 | -4.9422E-03 | 2.64485E-03 | -5.382E-04 | 3E-05 | 5.95E-06 | 7.55E-07 |
| 6 | 0 | -4.36161E-02 | 8.15E-05 | 3.70749E-03 | -1.5824E-03 | 2.61E-04 | -2.84E-06 | -1.89E-06 |
| 7 | 0 | -8.30232E-02 | 1.136849E-02 | -4.2653E-03 | 8.1745E-04 | -1.63E-04 | 9.84E-07 | -1.55E-12 |
| 9 | 0 | -6.7639E-03 | -9.87E-04 | 3.7564E-04 | 1.3021E-04 | -1.54E-04 | 5.26E-05 | -2.63E-07 |
| 10 | 0 | 4.75946E-03 | 5.25361E-03 | 6.1199E-04 | -2.87E-04 | -2.27E-04 | 5.83E-05 | 1.34E-07 |
| 11 | 0 | 2.690547E-02 | 4.38778E-03 | 9.7024E-04 | -1.7541E-03 | 2.47E-04 | -2.91E-05 | 2.14E-07 |
| 12 | -7.9787316 | 1.621541E-02 | 3.07348E-03 | 2.42223E-03 | -1.1522E-03 | -5.23E-04 | 1.53E-04 | -8.72E-09 |
| 13 | 0 | -1.24493E-02 | -2.1431E-03 | 2.31014E-03 | -3.794E-04 | -7.53E-06 | 5.76E-06 | -2.78E-07 |
| 14 | 0 | 3.52E-05 | -8.21E-03 | 8.19E-04 | 1.07E-03 | -2.7E-04 | 4.21E-05 | -2.27E-07 |
| 15 | 0 | 2.98E-02 | -1.89E-02 | 5.13E-03 | -2.64E-04 | -2.32E-04 | 2E-07 | -1.16E-13 |
| 16 | 0 | 3.58E-02 | -2.03E-02 | 7.55E-03 | -7.23E-04 | -1.45E-04 | 2.18E-05 | 2.27E-08 |
| 17 | 0 | -1.02E-01 | 1.52E-02 | 4.09E-03 | -1.55E-03 | 1.44E-04 | 1.8E+01 | 0 |
| 18 | 0 | -1.44E-01 | 4.79E-02 | -1.16E-02 | 1.54E-03 | -8.97E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.024 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9 | mm | 0.036 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.339993 | mm | 0.03 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.339993 | mm | 0.03 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
