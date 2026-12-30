# Miniature camera lens, 7 elements, 3.9 mm, f/1.55

- lens: US11635587B2/example-4
- source: US11635587B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 1.55
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens including
seven lenses of +--+0+, +--+-+-, +---+- or +--++- refractive powers". It has 7 elements and 14
aspheric surfaces. The focal length is 3.9 mm at f/1.55, with a half field of 38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.55 (focal length divided by entrance pupil diameter).
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.407 | air | stop |
| 2 | 1.8620 | 0.6911 | 1.544 / 55.86 | element 1, asphere |
| 3 | 5.9743 | 0.0351 | air | asphere |
| 4 | 4.3552 | 0.22 | 1.661 / 20.37 | element 2, asphere |
| 5 | 3.5663 | 0.414 | air | asphere |
| 6 | 14.5691 | 0.23 | 1.671 / 19.24 | element 3, asphere |
| 7 | 11.2601 | 0.0996 | air | asphere |
| 8 | 18.7418 | 0.4357 | 1.535 / 55.66 | element 4, asphere |
| 9 | 17.3784 | 0.229 | air | asphere |
| 10 | 4.3620 | 0.2642 | 1.614 / 25.58 | element 5, asphere |
| 11 | 2.5984 | 0.1094 | air | asphere |
| 12 | 2.3507 | 0.5592 | 1.535 / 55.66 | element 6, asphere |
| 13 | -2.9168 | 0.3097 | air | asphere |
| 14 | 11.0000 | 0.4294 | 1.535 / 55.66 | element 7, asphere |
| 15 | 1.2455 | 0.25 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 17 | infinity | 0.5252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.879571E-03 | 1.135722E-03 | 3.17425E-03 | -8.396044E-03 | 2.175425E-03 | 7.198892E-04 | -7.20663E-04 | 0 | 0 |
| 3 | 0 | -9.063926E-02 | 1.798202E-02 | -3.042054E-02 | 1.606866E-01 | -2.114925E-01 | 1.128694E-01 | -2.195085E-02 | 0 | 0 |
| 4 | 3.57987 | -8.784637E-02 | -4.313097E-02 | 6.532477E-02 | 1.257429E-01 | -2.310505E-01 | 1.328762E-01 | -2.547925E-02 | 0 | 0 |
| 5 | -1.433916 | 2.208839E-02 | -1.809259E-01 | 3.943992E-01 | -4.74336E-01 | 3.524512E-01 | -1.585439E-01 | 3.302828E-02 | 0 | 0 |
| 6 | 0 | 1.616469E-02 | -1.558701E-01 | 1.345622E-01 | -1.723786E-01 | 8.701926E-02 | -1.44819E-02 | 0 | 0 | 0 |
| 7 | 0 | 8.096085E-02 | -3.934715E-01 | 8.535627E-01 | -1.231386E+00 | 9.451489E-01 | -3.62748E-01 | 5.497897E-02 | 0 | 0 |
| 8 | 0 | -1.475449E-04 | -2.553176E-01 | 6.907474E-01 | -8.857353E-01 | 5.836128E-01 | -1.794432E-01 | 1.827355E-02 | 0 | 0 |
| 9 | 0 | -1.333043E-01 | 1.205376E-01 | -2.788012E-01 | 3.707915E-01 | -2.675485E-01 | 1.064185E-01 | -1.756349E-02 | 0 | 0 |
| 10 | 0 | -1.969999E-01 | 2.771811E-01 | -2.642428E-01 | 1.288321E-01 | -4.710746E-02 | 3.246398E-02 | -2.390043E-02 | 8.775803E-03 | -1.17E-03 |
| 11 | 0 | -3.011957E-01 | 1.763174E-01 | 1.280361E-01 | -3.690965E-01 | 3.434844E-01 | -1.77571E-01 | 5.386505E-02 | -8.926465E-03 | 6.213651E-04 |
| 12 | -9.5 | 5.031873E-02 | -1.850231E-01 | 2.797289E-01 | -2.629355E-01 | 1.367848E-01 | -4.116516E-02 | 7.410329E-03 | -7.711893E-04 | 3.695076E-05 |
| 13 | -6.5 | 2.229059E-01 | -1.865637E-01 | 1.427901E-01 | -1.1266E-01 | 5.868841E-02 | -1.798205E-02 | 3.164477E-03 | -2.98096E-04 | 1.174215E-05 |
| 14 | 0 | -2.694439E-01 | 1.939521E-01 | -1.139643E-01 | 5.925362E-02 | -2.163025E-02 | 4.964881E-03 | -6.819106E-04 | 5.127354E-05 | -1.630154E-06 |
| 15 | -5.996438 | -1.476702E-01 | 1.069773E-01 | -5.883388E-02 | 2.255227E-02 | -5.774777E-03 | 9.612594E-04 | -1.000253E-04 | 5.935884E-06 | -1.54346E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.0156 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.4 deg | 3.15 | mm | 0.063 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19.
