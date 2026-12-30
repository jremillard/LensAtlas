# Miniature camera lens, 6 elements, 6.75 mm

- lens: US11531186B2/example-2
- source: US11531186B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.75
- f_number: not given
- half_field_deg: 21.3
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Electronic imaging
device comprising two capturing devices". It has 6 elements and twelve aspheric surfaces. The focal
length is 6.75 mm, with a half field of 21.3 degrees. It is the long-focus lens of a phone with two
cameras.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.7607 in front of surface 1.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Half field: 21.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5016 | 0.9652 | 1.55 / 56.1 | element 1, asphere |
| 2 | 10.4925 | 0.1449 | air | asphere |
| 3 | 6.3016 | 0.2355 | 1.68 / 19.2 | element 2, asphere |
| 4 | 2.3986 | 0.472 | air | asphere |
| 5 | 12.0025 | 0.2176 | 1.68 / 19.2 | element 3, asphere |
| 6 | 9.7122 | 0.2798 | air | asphere |
| 7 | 11.2863 | 0.21 | 1.55 / 56.1 | element 4, asphere |
| 8 | 6.3574 | 1.05 | air | asphere |
| 9 | -13.078 | 0.2132 | 1.55 / 56.1 | element 5, asphere |
| 10 | 4.9731 | 0.5892 | air | asphere |
| 11 | -6.0362 | 1.0028 | 1.67 / 20.3 | element 6, asphere |
| 12 | -5.1547 | 0.03 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | plate |
| 14 | infinity | 0.1297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1592 | 6.48E-03 | -1.2569E-02 | 6.5813E-02 | -1.711E-01 | 2.6966E-01 | -2.5619E-01 | 1.4271E-01 | -4.2287E-02 | 4.9735E-03 |
| 2 | -4.6173 | 1.2961E-02 | 1.2828E-02 | 9.8735E-03 | -3.7803E-02 | -6.4575E-03 | 9.7384E-02 | -1.2791E-01 | 6.8116E-02 | -1.3184E-02 |
| 3 | 21.3006 | -4.5599E-02 | 1.6591E-01 | -3.6636E-01 | 1.1992E+00 | -2.8928E+00 | 4.2927E+00 | -3.7811E+00 | 1.8027E+00 | -3.5489E-01 |
| 4 | 3.5073 | -7.6905E-02 | 4.2672E-01 | -2.2815E+00 | 1.0693E+01 | -2.9182E+01 | 4.6012E+01 | -3.8625E+01 | 1.3254E+01 | 2.3605E-01 |
| 5 | 38.1963 | -4.2388E-02 | 1.0441E-01 | -2.8304E-01 | 2.1834E+00 | -6.402E+00 | 1.0464E+01 | -9.9214E+00 | 4.7702E+00 | -7.656E-01 |
| 6 | 9.5695 | 3.2864E-02 | -1.3567E-01 | 9.4035E-01 | -2.8065E+00 | 8.1478E+00 | -1.6866E+01 | 2.2141E+01 | -1.6896E+01 | 5.6358E+00 |
| 7 | 99 | 7.7033E-02 | -5.03E-01 | 1.3051E+00 | -2.6506E+00 | 4.9086E+00 | -6.1453E+00 | 4.7242E+00 | -2.1232E+00 | 4.3515E-01 |
| 8 | 18.2215 | 6.1315E-02 | -2.8754E-01 | 2.7377E-01 | 3.0724E-01 | -9.8342E-01 | 1.0374E+00 | -2.9771E-01 | -2.2728E-01 | 1.2409E-01 |
| 9 | 98.5705 | -1.5306E-01 | 1.6384E-01 | -4.5416E-01 | 6.343E-01 | -6.205E-01 | 4.1394E-01 | -1.8015E-01 | 4.7307E-02 | -5.6342E-03 |
| 10 | -33.827 | -9.9774E-02 | 1.5142E-01 | -2.8964E-01 | 2.9079E-01 | -1.7555E-01 | 6.3489E-02 | -1.2533E-02 | 1.005E-03 | 6.8646E-06 |
| 11 | -33.827 | -6.1604E-02 | 9.2568E-02 | -7.3939E-02 | 3.7593E-02 | -1.2734E-02 | 2.8689E-03 | -4.1114E-04 | 3.3713E-05 | -1.1988E-06 |
| 12 | -10 | -6.5648E-02 | 3.6134E-02 | -2.028E-02 | 6.8242E-03 | -7.2436E-04 | -2.0602E-04 | 7.4209E-05 | -8.8033E-06 | 3.7733E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.75 | mm | 0.14 | printed | table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 6.628 mm and the patent prints 6.75. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding (1.517, 1.546,
  1.666, 1.677), taken from the printed focal lengths of the single lenses, it is 6.732 mm.
- Real rays at 60 % of the aperture meet within 2.7 micrometers up to 85 % of the field, with these
  finer indices. Farther out they do not: steep edges with terms of high order cannot be followed
  with the printed digits, or a term is misprinted there.
- The table was read by an AI from the text of the patent and traced before it was taken.
