# Miniature camera lens, 6 elements, 6.9 mm

- lens: US11531186B2/example-1
- source: US11531186B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.9
- f_number: not given
- half_field_deg: 20.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Electronic imaging
device comprising two capturing devices". It has 6 elements and twelve aspheric surfaces. The focal
length is 6.9 mm, with a half field of 20.8 degrees. It is the long-focus lens of a phone with two
cameras.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.7739 in front of surface 1.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Half field: 20.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5044 | 0.9725 | 1.55 / 56.1 | element 1, asphere |
| 2 | 11.1768 | 0.137 | air | asphere |
| 3 | 6.4257 | 0.2201 | 1.68 / 19.2 | element 2, asphere |
| 4 | 2.3782 | 0.462 | air | asphere |
| 5 | 12.4049 | 0.21 | 1.68 / 19.2 | element 3, asphere |
| 6 | 13 | 0.1947 | air | asphere |
| 7 | 10.2202 | 0.21 | 1.55 / 56.1 | element 4, asphere |
| 8 | 5.2538 | 1.05 | air | asphere |
| 9 | -10.5154 | 0.22 | 1.55 / 56.1 | element 5, asphere |
| 10 | 5.8793 | 0.6874 | air | asphere |
| 11 | -5.2258 | 0.8358 | 1.67 / 20.3 | element 6, asphere |
| 12 | -5.092 | 0.1876 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | plate |
| 14 | infinity | 0.2523 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1562 | 6.716E-03 | -1.349E-02 | 6.6504E-02 | -1.6354E-01 | 2.4724E-01 | -2.2645E-01 | 1.2145E-01 | -3.438E-02 | 3.782E-03 |
| 2 | -4.5221 | 1.2553E-02 | 1.2382E-02 | 1.3709E-02 | -5.49E-02 | 3.6557E-02 | 3.3888E-02 | -7.312E-02 | 4.3187E-02 | -8.63E-03 |
| 3 | 22.3443 | -4.402E-02 | 1.5397E-01 | -3.3377E-01 | 1.1016E+00 | -2.6169E+00 | 3.8196E+00 | -3.3113E+00 | 1.5531E+00 | -3.0051E-01 |
| 4 | 3.5353 | -6.936E-02 | 2.972E-01 | -1.0376E+00 | 3.2839E+00 | -2.9779E+00 | -9.4976E+00 | 3.0793E+01 | -3.3957E+01 | 1.3707E+01 |
| 5 | 49.388 | -2.705E-02 | -4.929E-02 | 7.9855E-01 | -3.5589E+00 | 1.3577E+01 | -3.2546E+01 | 4.5362E+01 | -3.4024E+01 | 1.0614E+01 |
| 6 | 52.0303 | 4.1387E-02 | -1.1792E-01 | 4.4116E-01 | -4.7897E-01 | 4.5252E+00 | -1.9177E+01 | 3.7649E+01 | -3.6136E+01 | 1.3522E+01 |
| 7 | 99 | 4.9905E-02 | -3.3618E-01 | 5.5449E-01 | 6.1183E-01 | -3.2176E+00 | 5.4858E+00 | -4.3011E+00 | 1.0649E+00 | 1.5022E-01 |
| 8 | 20.6398 | 1.9842E-02 | -4.1903E-01 | 2.1891E+00 | -9.2424E+00 | 2.6763E+01 | -4.8529E+01 | 5.2897E+01 | -3.1449E+01 | 7.7821E+00 |
| 9 | 75.3077 | -2.5097E-01 | 1.584E-01 | 1.0544E-02 | -3.2875E-01 | 4.1601E-01 | -2.5835E-01 | 5.697E-02 | 1.3078E-02 | -5.51E-03 |
| 10 | -55.4511 | -2.019E-01 | 2.1286E-01 | -1.396E-01 | 1.6912E-02 | 4.4E-02 | -4.145E-02 | 1.7989E-02 | -3.89E-03 | 3.24E-04 |
| 11 | -26.1654 | -2.946E-02 | -4.09E-03 | 3.7894E-02 | -2.57E-02 | 8.563E-03 | -1.69E-03 | 2.06E-04 | -1.5E-05 | 4.84E-07 |
| 12 | -10 | -4.034E-02 | 7.92E-05 | 6.784E-03 | -6.65E-03 | 5.152E-03 | -2.08E-03 | 4.35E-04 | -4.6E-05 | 1.91E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.9 | mm | 0.15 | printed | table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 6.768 mm and the patent prints 6.9. The indices are printed with two
  decimals only, which explains the difference: with indices inside this rounding (1.517, 1.545,
  1.666, 1.677), taken from the printed focal lengths of the single lenses, it is 6.929 mm.
- Real rays at 60 % of the aperture meet within 2.5 micrometers up to 70 % of the field, with these
  finer indices. Farther out they do not: steep edges with terms of high order cannot be followed
  with the printed digits, or a term is misprinted there.
- The table was read by an AI from the text of the patent and traced before it was taken.
