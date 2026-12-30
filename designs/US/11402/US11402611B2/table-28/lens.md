# Miniature camera lens, 5 elements, 3.49 mm

- lens: US11402611B2/table-28
- source: US11402611B2
- example: Table 28, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.49
- f_number: not given
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system
and camera device including five lenses of ++-+-, ++--- or ++--+ refractive powers". It has 5
elements and 10 aspheric surfaces. The focal length is 3.49 mm, with a half field of 40.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4178 | 0.356 | 1.54 / 56.1 | element 1, asphere |
| 2 | 1.8031 | 0.2462 | air | asphere |
| 3 | 2.2897 | 0.553 | 1.54 / 56.1 | element 2, asphere |
| 4 | -11.6042 | 0.03 | air | asphere |
| 5 | 4.0327 | 0.2343 | 1.66 / 20.4 | element 3, asphere |
| 6 | 2.3205 | 0.541 | air | asphere |
| 7 | -5.8707 | 0.7216 | 1.64 / 23.5 | element 4, asphere |
| 8 | -5.4995 | 0.031 | air | asphere |
| 9 | 1.358 | 0.4565 | 1.54 / 56.1 | element 5, asphere |
| 10 | 1.0162 | 0.4931 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.4072 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.176 | 2.6946E-01 | -4.1326E-01 | 6.084E-01 | -9.5835E-01 | 1.1465E+00 | -9.5043E-01 | 3.7043E-01 |
| 2 | -8.4355 | 9.8398E-02 | -2.1966E-01 | -2.7822E-02 | 4.1105E-01 | -9.6568E-01 | 9.4958E-01 | -2.659E-01 |
| 3 | -16.5379 | 9.3125E-02 | -2.6333E-01 | -2.7208E-02 | 7.6995E-01 | -2.2043E+00 | 2.7197E+00 | -1.1124E+00 |
| 4 | -87.6338 | -1.6986E-01 | 2.0811E-02 | 2.986E-01 | -1.1343E+00 | 1.7134E+00 | -1.1246E+00 | 2.731E-01 |
| 5 | 10.5087 | -1.147E-01 | 5.1097E-02 | 8.7926E-02 | -8.1169E-02 | -2.9758E-01 | 5.8355E-01 | -3.3647E-01 |
| 6 | -10.6291 | 1.4664E-01 | -2.4917E-01 | 6.5223E-01 | -1.1319E+00 | 1.2473E+00 | -7.973E-01 | 2.1226E-01 |
| 7 | 13.3405 | 1.389E-01 | -4.6188E-01 | 1.1752E+00 | -3.1455E+00 | 6.1908E+00 | -8.27E+00 | 6.9853E+00 |
| 8 | -99 | -1.32E-01 | 3.1629E-01 | -4.837E-01 | 4.1603E-01 | -2.2077E-01 | 7.1604E-02 | -1.3143E-02 |
| 9 | -4.8914 | -3.2273E-01 | 3.0593E-01 | -2.6262E-01 | 1.5424E-01 | -5.5618E-02 | 1.2295E-02 | -1.6372E-03 |
| 10 | -2.1508 | -3.2313E-01 | 2.7873E-01 | -1.8557E-01 | 8.6703E-02 | -2.7768E-02 | 5.914E-03 | -7.9065E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | -3.3652E+00 | 6.9914E-01 |
| 8 | 1.1065E-03 | -1.6863E-05 |
| 9 | 1.2109E-04 | -3.8348E-06 |
| 10 | 5.9498E-05 | -1.9122E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.49 | mm | 0.014 | printed | lens table of Table 28 in text.md |
| f_element1 | focal length of element 1 in air |  | 9.2 | mm | 0.0736 | printed | lens table of Table 28 in text.md |
| f_element2 | focal length of element 2 in air |  | 3.56 | mm | 0.0285 | printed | lens table of Table 28 in text.md |
| f_element3 | focal length of element 3 in air |  | -8.75 | mm | 0.07 | printed | lens table of Table 28 in text.md |
| f_element4 | focal length of element 4 in air |  | 77.31 | mm | 0.618 | printed | lens table of Table 28 in text.md |
| f_element5 | focal length of element 5 in air |  | -14.01 | mm | 0.112 | printed | lens table of Table 28 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 3.51801),
  `f_element1` (calculated 9.28024), `f_element2` (calculated 3.59153). The patent means something
  else, or the number was misread.
