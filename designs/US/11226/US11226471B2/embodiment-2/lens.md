# Wide-angle lens, 5 elements, 2.21 mm

- lens: US11226471B2/embodiment-2
- source: US11226471B2
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.21
- f_number: not given
- half_field_deg: 58.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.21 mm, with a half field of 58.5 degrees.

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
- Half field: 58.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.2893 | 0.5 | 1.53 / 55.8 | element 1, asphere |
| 2 | 2.0687 | 0.8757 | air | asphere |
| 3 | infinity | 0.1291 | air | stop in the patent, stop |
| 4 | 8.5809 | 1.2142 | 1.62 / 23.5 | 3 in the patent, element 2, asphere |
| 5 | -2.5282 | 0.578 | air | 4 in the patent, asphere |
| 6 | -9.5377 | 1.1267 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -3.0653 | 0.2385 | air | 6 in the patent, asphere |
| 8 | -20.231 | 0.4738 | 1.62 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | 236.7184 | 0.1319 | air | 8 in the patent, asphere |
| 10 | 2.061 | 1.0429 | 1.53 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | 3.9009 | 0.331 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 1.1482 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.9087E-02 | -7.5992E-02 | 4.7E-02 | -2.0533E-02 | 5.6172E-03 | -8.4995E-04 | 5.3751E-05 |
| 2 | 0 | 1.6465E-01 | -1.2285E-01 | 1.7774E-01 | -1.7747E-01 | 1.1239E-01 | -3.5806E-02 | 4.5041E-03 |
| 4 | 0 | -6.9844E-03 | -2.7964E-02 | 3.9514E-02 | -2.9646E-02 | 8.1222E-03 | 2.4475E-04 | -3.1358E-04 |
| 5 | 0 | 1.3885E-03 | -2.9923E-03 | -6.6168E-05 | -1.1022E-04 | -6.4042E-04 | 2.8798E-04 | -4.341E-05 |
| 6 | 0 | 1.3711E-02 | 4.8909E-03 | -1.7996E-03 | -7.6668E-06 | -7.0625E-06 | 9.1261E-06 | -7.9786E-07 |
| 7 | 0 | 1.3653E-02 | -1.6733E-02 | 1.4097E-02 | -5.1898E-03 | 9.28E-04 | -8.4005E-05 | 3.1848E-06 |
| 8 | 0 | 6.4216E-02 | -4.8051E-02 | 2.0303E-02 | -5.7661E-03 | 1.0104E-03 | -8.54E-05 | 1.8279E-06 |
| 9 | 0 | 6.7849E-02 | -1.0331E-01 | 6.3245E-02 | -2.3736E-02 | 5.4211E-03 | -6.6174E-04 | 3.3489E-05 |
| 10 | 0 | 4.0099E-03 | -9.2323E-02 | 6.1038E-02 | -3.1791E-02 | 1.0151E-02 | -1.6932E-03 | 1.104E-04 |
| 11 | 0 | 4.6468E-02 | -5.0418E-02 | 1.5252E-02 | -3.5908E-03 | 7.7023E-04 | -1.1027E-04 | 6.628E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.21 | mm | 0.00884 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
