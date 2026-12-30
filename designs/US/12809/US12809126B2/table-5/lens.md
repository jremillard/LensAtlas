# Camera lens, 6 elements, 11 mm

- lens: US12809126B2/table-5
- source: US12809126B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LG INNOTEK CO., LTD. from the patent "Optical system and camera module comprising
same". It has 6 elements and 12 aspheric surfaces. The focal length is 11 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.792 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 6.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.115 | 1.486 | 1.5343 / 55.656 | element 1, asphere |
| 2 | 18.970 | 0.05 | air | asphere |
| 3 | 5.482 | 0.305 | 1.6714 / 19.238 | element 2, asphere |
| 4 | 3.349 | 1.075 | air | asphere |
| 5 | 17.723 | 0.404 | 1.5343 / 55.656 | element 3, asphere |
| 6 | 14.114 | 0.919 | air | asphere |
| 7 | -3.358 | 0.443 | 1.6714 / 19.238 | element 4, asphere |
| 8 | -17.782 | 0.155 | air | asphere |
| 9 | 4.357 | 0.886 | 1.567 / 37.565 | element 5, asphere |
| 10 | -1.568 | 0.121 | air | asphere |
| 11 | -2.037 | 0.514 | 1.5343 / 55.656 | element 6, asphere |
| 12 | 5.820 | 0.444 | air | asphere |
| 13 | infinity | 0.21 | 1.5231 / 54.490 | filter or cover glass |
| 14 | infinity | 4.487 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A10 | A12 | A14 | A16 | A18 | A20 | A22 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.046381908 | 1.43378E-04 | -6.6529E-04 | 7.99753E-04 | -5.8769E-04 | 2.55937E-04 | -6.84E-05 | 1.08E-05 | -9.28E-07 | 3.24E-08 |
| 2 | 0 | -2.44845E-03 | 2.14082E-04 | -1.3306E-04 | -1.65E-05 | 1.74E-05 | -3.41E-06 | 1.9E-07 | 0 | 0 |
| 3 | 0 | -1.273479E-02 | 1.545415E-03 | 8.2E-05 | -1.9381E-04 | 9.37E-05 | -1.62E-05 | 1.01E-06 | 0 | 0 |
| 4 | -0.98149433 | -8.92919E-03 | 1.761674E-03 | 9.76E-05 | -1.3644E-04 | 8.71E-05 | -1.71E-05 | 1.87E-06 | 0 | 0 |
| 5 | 0 | -1.35381E-02 | -5.37051E-03 | 3.560648E-03 | -1.86887E-03 | 6.34867E-04 | -9.78E-05 | 5.7E-06 | 0 | 0 |
| 6 | 0 | -8.72241E-03 | -5.9172E-03 | 4.269246E-03 | -2.12046E-03 | 6.86197E-04 | -1.0807E-04 | 6.77E-06 | 0 | 0 |
| 7 | 0 | 1.0629187E-02 | -1.06217E-03 | -2.61445E-03 | 3.237134E-03 | -1.83686E-03 | 5.87729E-04 | -1.0881E-04 | 1.09E-05 | -4.69E-07 |
| 8 | 0 | -8.914484E-02 | 6.2891248E-02 | -3.704833E-02 | 1.6325642E-02 | -5.03812E-03 | 1.03419E-03 | -1.3315E-04 | 9.65E-06 | -2.99E-07 |
| 9 | -2.91888087 | -1.1997467E-01 | 5.8240752E-02 | -2.405694E-02 | 8.425136E-03 | -2.22717E-03 | 3.97471E-04 | -4.45E-05 | 2.82E-06 | -7.75E-08 |
| 10 | -6.29906879 | -2.691704E-02 | 1.7801583E-02 | -6.22822E-03 | 1.822405E-03 | -4.2723E-04 | 6.78E-05 | -6.53E-06 | 3.44E-07 | -7.58E-09 |
| 11 | -11.3467528 | 9.88836E-03 | 4.835096E-03 | -4.22249E-03 | 1.305575E-03 | -2.2878E-04 | 2.46E-05 | -1.61E-06 | 5.83E-08 | -9.03E-10 |
| 12 | 0 | -2.106639E-02 | 1.512609E-03 | 9.72E-05 | -7.49E-05 | 1.52E-05 | -1.76E-06 | 1.21E-07 | -4.69E-09 | 7.96E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11 | mm | 0.063 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 5 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
- "Img" of the value table is taken as the image height; it fits the printed focal length and total
  length.
