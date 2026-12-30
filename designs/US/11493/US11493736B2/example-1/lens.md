# Miniature camera lens, 7 elements, 3.93 mm

- lens: US11493736B2/example-1
- source: US11493736B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 13 aspheric surfaces. The focal length is 3.93 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.132 | 0.1578 | 1.54 / 55.7 | element 1, asphere |
| 2 | 3.9661 | 0.01 | air | asphere |
| 3 | 2.1213 | 0.3795 | 1.55 / 64.1 | element 2 |
| 4 | 112.8492 | 0.01 | air | asphere |
| 5 | 1.8195 | 0.14 | 1.67 / 20.4 | element 3, asphere |
| 6 | 1.4602 | 0.0644 | air | asphere |
| 7 | 3.703 | 0.2424 | 1.54 / 55.7 | element 4, asphere |
| 8 | 6.7617 | 0.4818 | air | asphere |
| 9 | -3.3054 | 0.27 | 1.67 / 20.4 | element 5, asphere |
| 10 | -7.1671 | 0.0878 | air | asphere |
| 11 | -4.6318 | 0.5426 | 1.55 / 64.1 | element 6, asphere |
| 12 | -1.7723 | 0.807 | air | asphere |
| 13 | 2.7062 | 0.6067 | 1.54 / 55.7 | element 7, asphere |
| 14 | 1.2268 | 0.4847 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.4053 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.1086E-02 | 3.8645E-02 | -4.4949E-03 | 1.3039E-03 | 0 | 0 | 0 |
| 2 | 0 | -1.3484E-01 | 9.1358E-02 | -2.4898E-02 | 6.0561E-03 | 0 | 0 | 0 |
| 4 | 99 | 1.0638E-01 | -6.7912E-02 | -4.6799E-03 | 2.1208E-02 | 0 | 0 | 0 |
| 5 | -4.7521 | -1.5145E-01 | 7.0156E-02 | -1.7582E-03 | 1.1549E-02 | 0 | 0 | 0 |
| 6 | -3.1748 | -1.3621E-01 | 6.7827E-02 | 0 | 0 | 0 | 0 | 0 |
| 7 | 14.9612 | 1.6299E-01 | -5.2089E-02 | 3.1466E-02 | 1.5108E-03 | 0 | 0 | 0 |
| 8 | 26.8437 | 6.1128E-02 | 1.5954E-02 | 1.6139E-02 | 9.8558E-03 | 0 | 0 | 0 |
| 9 | 13.2733 | -2.0763E-01 | 2.296E-01 | -5.4737E-01 | 5.1261E-01 | 0 | 0 | 0 |
| 10 | 40.0508 | -3.2844E-01 | 4.1105E-01 | -3.2477E-01 | 1.5794E-01 | 0 | 0 | 0 |
| 11 | 7.6277 | -2.7185E-01 | 3.0866E-01 | 2.0637E-01 | -4.8958E-01 | 3.0269E-01 | -6.7627E-02 | 0 |
| 12 | -0.4988 | -1.1812E-01 | 1.5331E-01 | -1.1507E-01 | 1.2459E-01 | -6.1626E-02 | 9.8888E-03 | 0 |
| 13 | -15.4003 | -2.6578E-01 | 1.311E-01 | -2.9759E-02 | -4.835E-03 | 5.4814E-03 | -1.5234E-03 | 1.9E-04 |
| 14 | -5.3253 | -1.2146E-01 | 5.7758E-02 | -1.922E-02 | 3.8956E-03 | -4.5369E-04 | 2.139E-05 | 7.856E-07 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | -9.1624E-06 |
| 14 | -8.8419E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | lens table of Example 1 in text.md |
| f_element1 | focal length of element 1 in air |  | -275.61 | mm | 2.2 | printed | lens table of Example 1 in text.md |
| f_element6 | focal length of element 6 in air |  | 4.93 | mm | 0.0394 | printed | lens table of Example 1 in text.md |
| f_element2 | focal length of element 2 in air |  | 3.96 | mm | 0.0317 | printed | lens table of Example 1 in text.md |
| f_element7 | focal length of element 7 in air |  | -4.88 | mm | 0.039 | printed | lens table of Example 1 in text.md |
| f_element3 | focal length of element 3 in air |  | -13.14 | mm | 0.105 | printed | lens table of Example 1 in text.md |
| f_element4 | focal length of element 4 in air |  | 14.84 | mm | 0.119 | printed | lens table of Example 1 in text.md |
| f_element5 | focal length of element 5 in air |  | -9.47 | mm | 0.0758 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element6` (calculated
  4.89029), `f_element2` (calculated 3.92602). The patent means something else, or the number was
  misread.
