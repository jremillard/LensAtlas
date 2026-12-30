# Miniature camera lens, 6 elements, 6.9 mm

- lens: US11531186B2/example-4
- source: US11531186B2
- example: Example 4, in text.md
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
- Stop: -0.7751 in front of surface 1.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Half field: 20.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5038 | 0.9665 | 1.55 / 56.1 | element 1, asphere |
| 2 | 11.1483 | 0.1374 | air | asphere |
| 3 | 6.3859 | 0.218 | 1.68 / 19.2 | element 2, asphere |
| 4 | 2.3823 | 0.4553 | air | asphere |
| 5 | 12.5749 | 0.21 | 1.68 / 19.2 | element 3, asphere |
| 6 | 12.8161 | 0.1929 | air | asphere |
| 7 | 10.1243 | 0.21 | 1.55 / 56.1 | element 4, asphere |
| 8 | 5.2396 | 1.05 | air | asphere |
| 9 | -9.9443 | 0.22 | 1.55 / 56.1 | element 5, asphere |
| 10 | 6.8458 | 0.706 | air | asphere |
| 11 | -4.9258 | 0.8333 | 1.67 / 20.3 | element 6, asphere |
| 12 | -5.3 | 0.1876 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | plate |
| 14 | infinity | 0.2523 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1551 | 6.831E-03 | -1.335E-02 | 6.6675E-02 | -1.6405E-01 | 2.4743E-01 | -2.2586E-01 | 1.2079E-01 | -3.412E-02 | 3.741E-03 |
| 2 | -4.2495 | 1.2498E-02 | 1.2395E-02 | 1.3554E-02 | -5.438E-02 | 3.591E-02 | 3.4189E-02 | -7.297E-02 | 4.3019E-02 | -8.59E-03 |
| 3 | 22.5282 | -4.419E-02 | 1.5422E-01 | -3.361E-01 | 1.1198E+00 | -2.6753E+00 | 3.9224E+00 | -3.4128E+00 | 1.6062E+00 | -3.1194E-01 |
| 4 | 3.5831 | -6.82E-02 | 2.7797E-01 | -8.5582E-01 | 2.3192E+00 | 2.4715E-01 | -1.6356E+01 | 3.9833E+01 | -4.0666E+01 | 1.5849E+01 |
| 5 | 55.3735 | -2.801E-02 | -4.346E-02 | 7.4265E-01 | -3.0449E+00 | 1.1401E+01 | -2.7519E+01 | 3.8824E+01 | -2.9577E+01 | 9.3915E+00 |
| 6 | 58.9461 | 3.5374E-02 | -5.361E-02 | -1.1906E-01 | 2.8622E+00 | -7.2976E+00 | 6.1962E+00 | 5.3666E+00 | -1.3944E+01 | 7.201E+00 |
| 7 | 98.5357 | 4.3539E-02 | -2.9119E-01 | 2.8706E-01 | 1.9143E+00 | -7.105E+00 | 1.2729E+01 | -1.2473E+01 | 6.106E+00 | -1.1474E+00 |
| 8 | 20.9408 | 1.6076E-02 | -3.7053E-01 | 1.7946E+00 | -7.3827E+00 | 2.1561E+01 | -3.9686E+01 | 4.3986E+01 | -2.6572E+01 | 6.6661E+00 |
| 9 | 66.2678 | -1.9939E-01 | 9.0724E-02 | 9.0106E-02 | -4.8351E-01 | 6.9199E-01 | -5.6109E-01 | 2.4811E-01 | -5.09E-02 | 3.227E-03 |
| 10 | -37.1733 | -1.6234E-01 | 1.4609E-01 | -5.264E-02 | -9.043E-02 | 1.4573E-01 | -1.0506E-01 | 4.2339E-02 | -9.05E-03 | 7.88E-04 |
| 11 | -49.9637 | -5.101E-02 | 2.4819E-02 | 1.3295E-02 | -1.275E-02 | 4.255E-03 | -7.8E-04 | 8.63E-05 | -5.6E-06 | 1.71E-07 |
| 12 | -10 | -3.789E-02 | -3.64E-03 | 1.0956E-02 | -9.23E-03 | 5.9E-03 | -2.14E-03 | 4.19E-04 | -4.2E-05 | 1.67E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.9 | mm | 0.16 | printed | table of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 6.764 mm and the patent prints 6.9. The indices are printed with two
  decimals only, which explains the difference: with indices inside this rounding (1.517, 1.545,
  1.666, 1.678), taken from the printed focal lengths of the single lenses, it is 6.936 mm.
- Real rays at 60 % of the aperture meet within 3.2 micrometers up to 70 % of the field, with these
  finer indices. Farther out they do not: steep edges with terms of high order cannot be followed
  with the printed digits, or a term is misprinted there.
- The table was read by an AI from the text of the patent and traced before it was taken.
