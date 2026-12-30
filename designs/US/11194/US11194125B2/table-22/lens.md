# Miniature camera lens, 3 elements, 4.07 mm

- lens: US11194125B2/table-22
- source: US11194125B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.07
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Iris lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 4.07 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 260 from surface 1.
- Stop: 0.2 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 1.45.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0797 | 0.6526 | 1.53 / 55.8 | element 1, asphere |
| 2 | 3.3396 | 0.8187 | air | asphere |
| 3 | -4.9229 | 0.24 | 1.53 / 55.8 | element 2, asphere |
| 4 | 5.5747 | 0.6385 | air | asphere |
| 5 | -8.8702 | 0.3307 | 1.53 / 55.8 | element 3, asphere |
| 6 | 16.5497 | 0.4095 | air | asphere |
| 7 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 8 | infinity | 0.4051 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1889 | 8.0611E-03 | -1.8992E-02 | 1.857E-01 | -5.8486E-01 | 1.0407E+00 | -9.3072E-01 | 3.4685E-01 | 0 | 0 |
| 2 | 8.1297 | -2.2001E-03 | 1.9288E-02 | -1.3183E-01 | 3.8266E-01 | -6.2426E-01 | 5.1899E-01 | -1.622E-01 | 0 | 0 |
| 3 | -87.1979 | -3.2833E-01 | -6.06E-02 | -3.6752E+00 | 1.0216E+01 | 1.6359E+02 | -2.0617E+03 | 9.9725E+03 | -2.3013E+04 | 2.0915E+04 |
| 4 | -99 | 5.7321E-01 | -2.3752E+00 | 7.303E+00 | -2.0133E+00 | -1.3303E+02 | 7.5692E+02 | -2.0879E+03 | 2.9933E+03 | -1.7764E+03 |
| 5 | 49.999 | -6.4829E-02 | 7.4466E-03 | 5.5089E-01 | -1.856E+00 | 3.802E+00 | -5.0604E+00 | 4.0427E+00 | -1.7219E+00 | 2.9596E-01 |
| 6 | -99 | -1.5443E-01 | 4.4545E-02 | -1.4403E-01 | 5.4358E-01 | -1.2133E+00 | 1.6117E+00 | -1.2748E+00 | 5.463E-01 | -9.6715E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.07 | mm | 0.0349 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2 the focal length is
  4.042 mm and the rays meet; with the printed ones it is 4.042 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- The aspheric terms of surfaces 3 to 6 in this table are the same as those of the table for
  surfaces 3 to 6 two examples before, although the radii differ. With them the rays at the edge of
  the aperture miss each other by up to 0.27 mm. The right terms are not in the text.
