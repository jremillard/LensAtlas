# Miniature camera lens, 6 elements, 3.5 mm

- lens: US11886039B2/table-19
- source: US11886039B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 3.5 mm, with a half field of
41.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3067 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 41.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2598 | 0.5112 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.4347 | 0.0566 | air | asphere |
| 3 | 7.1376 | 0.21 | 1.68 / 19.2 | element 2, asphere |
| 4 | 3.0783 | 0.2179 | air | asphere |
| 5 | 19.9649 | 0.2242 | 1.55 / 56.1 | element 3, asphere |
| 6 | 15.7414 | 0.1037 | air | asphere |
| 7 | 5.6979 | 0.2302 | 1.68 / 19.2 | element 4, asphere |
| 8 | 6.9731 | 0.5147 | air | asphere |
| 9 | 4.2298 | 0.4723 | 1.55 / 56.1 | element 5, asphere |
| 10 | -4.2407 | 0.5651 | air | asphere |
| 11 | -1.6473 | 0.315 | 1.55 / 56.1 | element 6, asphere |
| 12 | 5.5678 | 0.3183 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.1508 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.3739 | -2.913E-02 | 9.6542E-02 | -1.1118E+00 | 6.0109E+00 | -2.0259E+01 | 4.175E+01 | -5.1834E+01 | 3.5327E+01 | -1.0184E+01 |
| 2 | -1.3051 | -1.9241E-01 | 1.2968E-01 | 1.1037E+00 | -8.2666E+00 | 3.3701E+01 | -8.5005E+01 | 1.2839E+02 | -1.0537E+02 | 3.5935E+01 |
| 3 | 0 | -2.2848E-01 | 2.9311E-01 | 2.2059E+00 | -1.6393E+01 | 6.5356E+01 | -1.6062E+02 | 2.3864E+02 | -1.9401E+02 | 6.5919E+01 |
| 4 | -4.2507 | -5.534E-02 | 4.2815E-01 | -1.5633E+00 | 1.3878E+01 | -7.6665E+01 | 2.4251E+02 | -4.3839E+02 | 4.2274E+02 | -1.6645E+02 |
| 5 | 98.9588 | -1.9162E-01 | 1.3608E+00 | -1.3027E+01 | 7.4894E+01 | -2.8442E+02 | 6.8972E+02 | -1.0267E+03 | 8.4679E+02 | -2.9041E+02 |
| 6 | 0 | -4.3846E-01 | 2.2791E+00 | -1.2194E+01 | 4.696E+01 | -1.2996E+02 | 2.4276E+02 | -2.9125E+02 | 2.0273E+02 | -6.1188E+01 |
| 7 | 0 | -6.6648E-01 | 1.6478E+00 | -4.0877E+00 | 5.8052E+00 | 1.6142E+00 | -2.3598E+01 | 4.13E+01 | -3.0863E+01 | 8.6058E+00 |
| 8 | 0 | -4.7999E-01 | 9.3909E-01 | -2.4747E+00 | 5.8106E+00 | -9.8802E+00 | 1.1381E+01 | -8.0606E+00 | 3.0968E+00 | -4.9079E-01 |
| 9 | 4.5951 | -1.24E-01 | 1.0388E-01 | -1.8483E-01 | 2.6777E-01 | -3.794E-01 | 3.0142E-01 | -1.2301E-01 | 2.4829E-02 | -1.98E-03 |
| 10 | -25.4005 | -4.388E-02 | -6.01E-02 | 3.7389E-01 | -5.491E-01 | 3.8065E-01 | -1.4507E-01 | 3.1156E-02 | -3.52E-03 | 1.62E-04 |
| 11 | -8.2599 | -5.8616E-01 | 7.7203E-01 | -5.2175E-01 | 2.1781E-01 | -5.886E-02 | 1.0317E-02 | -1.13E-03 | 7.04E-05 | -1.9E-06 |
| 12 | -2.8017 | -3.1262E-01 | 3.1632E-01 | -1.9541E-01 | 7.5563E-02 | -1.829E-02 | 2.636E-03 | -2E-04 | 5.61E-06 | 6.36E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.0611 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.678 for 1.68 / 19.2 the focal length is 3.495 mm and the rays meet; with the printed ones it is
  3.447 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
