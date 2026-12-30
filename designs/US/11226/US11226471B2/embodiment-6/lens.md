# Wide-angle lens, 5 elements, 1.61 mm

- lens: US11226471B2/embodiment-6
- source: US11226471B2
- example: Embodiment 6, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.61
- f_number: not given
- half_field_deg: 75.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 1.61 mm, with a half field of 75.9 degrees.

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
- Half field: 75.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.6501 | 0.5375 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.9094 | 0.5956 | air | asphere |
| 3 | infinity | 0.1393 | air | stop in the patent, stop |
| 4 | 43.4512 | 1.8791 | 1.62 / 23.5 | 3 in the patent, element 2, asphere |
| 5 | -2.3474 | 0.05 | air | 4 in the patent, asphere |
| 6 | 4.344 | 0.9139 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | 6.2918 | 0.2697 | air | 6 in the patent, asphere |
| 8 | 4.9214 | 0.8831 | 1.62 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | -5.3467 | 0.1352 | air | 8 in the patent, asphere |
| 10 | 2.2096 | 0.7913 | 1.53 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | 2.5726 | 0.464 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.5399 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.1848E-01 | -7.9273E-02 | 4.7614E-02 | -2.0567E-02 | 5.6172E-03 | -8.4995E-04 | 5.3751E-05 |
| 2 | 0 | 2.1965E-01 | -9.9613E-02 | 1.6577E-01 | -1.3264E-01 | 1.1239E-01 | -3.5806E-02 | 4.5041E-03 |
| 4 | 0 | -1.2605E-02 | -3.58E-02 | 4.2572E-02 | -2.8874E-02 | 8.1222E-03 | 2.4475E-04 | -3.1358E-04 |
| 5 | 0 | -1.5651E-02 | -2.9704E-03 | 5.8594E-04 | 5.7354E-05 | -6.4042E-04 | 2.8798E-04 | -4.341E-05 |
| 6 | 0 | -1.4415E-02 | 6.4902E-03 | -1.2483E-03 | -4.1058E-05 | -7.0651E-06 | 9.1261E-06 | -7.9786E-07 |
| 7 | 0 | -1.2859E-02 | -1.7905E-02 | 1.4351E-02 | -5.1431E-03 | 9.28E-04 | -8.4005E-05 | 3.1848E-06 |
| 8 | 0 | 4.1991E-02 | -3.8691E-02 | 1.7844E-02 | -5.4871E-03 | 1.0104E-03 | -8.54E-05 | 1.8279E-06 |
| 9 | 0 | 1.1346E-01 | -1.0896E-01 | 6.334E-02 | -2.3718E-02 | 5.4211E-03 | -6.6174E-04 | 3.3489E-05 |
| 10 | 0 | 6.4989E-02 | -1.1895E-01 | 6.6043E-02 | -3.1895E-02 | 1.0151E-02 | -1.6932E-03 | 1.104E-04 |
| 11 | 0 | 5.4725E-02 | -5.8346E-02 | 7.4827E-03 | 3.1368E-03 | -1.2095E-03 | 1.5307E-04 | -6.936E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.61 | mm | 0.00644 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
