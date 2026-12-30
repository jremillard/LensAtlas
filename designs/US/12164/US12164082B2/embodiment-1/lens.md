# Miniature camera lens, 7 elements, 1.71 mm

- lens: US12164082B2/embodiment-1
- source: US12164082B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.71
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 1.71 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2621 behind surface 2, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 0.28 | 1.78 / 49.6 | element 1, asphere |
| 2 | 2.0143 | 0.2603 | air | asphere |
| 3 | 4.0994 | 0.5505 | 1.59 / 61.2 | element 2, asphere |
| 4 | -3.9761 | 0.0615 | air | asphere |
| 5 | 2.3012 | 0.25 | 1.67 / 20.4 | element 3, asphere |
| 6 | 1.8103 | 0.0532 | air | asphere |
| 7 | 1.7487 | 0.8443 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.3194 | 0.03 | air | asphere |
| 9 | -2.3209 | 0.25 | 1.67 / 20.4 | element 5, asphere |
| 10 | -2.7108 | 0.03 | air | asphere |
| 11 | 9.5113 | 0.28 | 1.65 / 23.5 | element 6, asphere |
| 12 | 5.3148 | 0.0347 | air | asphere |
| 13 | 0.6707 | 0.3011 | 1.54 / 55.9 | element 7, asphere |
| 14 | 0.4872 | 0.5191 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.8481 | 6.5969E-01 | -1.0002E+00 | 1.3723E+00 | -1.2692E+00 | 5.0543E-01 | 0 | 0 |
| 2 | -4.3602 | 1.3073E+00 | -9.178E-01 | 3.5807E+00 | -4.2268E+00 | 1.0961E+01 | 0 | 0 |
| 3 | -0.7982 | 2.3775E-01 | -5.6415E-01 | 0 | 0 | 0 | 0 | 0 |
| 4 | -43.5342 | -7.8742E-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 5.5357 | -6.5545E-01 | -3.1712E-01 | -1.4997E+00 | 6.254E+00 | -7.9305E+00 | 4.6976E+00 | 0 |
| 6 | -11.6388 | -1.2962E-01 | -2.7596E-01 | -1.1207E-01 | 5.8726E-01 | -2.4798E-01 | 0 | 0 |
| 7 | 2.0805 | -4.2531E-01 | 9.6382E-01 | -2.1936E+00 | 4.0935E+00 | -6.1861E+00 | 5.6124E+00 | -2.1606E+00 |
| 8 | -0.2323 | -1.5093E+00 | 9.1005E+00 | -3.0209E+01 | 6.1358E+01 | -7.2182E+01 | 4.4836E+01 | -1.1288E+01 |
| 9 | 4.0565 | -1.4214E+00 | 9.6181E+00 | -3.1351E+01 | 6.0189E+01 | -6.6848E+01 | 3.9605E+01 | -9.7218E+00 |
| 10 | 1.1963 | -7.709E-02 | 1.6661E+00 | -6.2826E+00 | 1.0601E+01 | -8.7421E+00 | 3.4651E+00 | -5.2846E-01 |
| 11 | -2.3012 | 1.1774E+00 | -3.4181E+00 | 4.7606E+00 | -6.0129E+00 | 5.8183E+00 | -2.9947E+00 | 5.9202E-01 |
| 12 | -29.4346 | 1.5515E+00 | -4.2232E+00 | 5.7189E+00 | -4.5842E+00 | 2.1763E+00 | -5.6194E-01 | 6.034E-02 |
| 13 | -0.8786 | -9.9206E-01 | -1.0546E-01 | 1.7336E+00 | -2.1626E+00 | 1.2565E+00 | -3.6155E-01 | 4.1315E-02 |
| 14 | -2.5526 | -5.5695E-01 | 5.2914E-01 | -3.1692E-01 | 1.1452E-01 | -2.267E-02 | 1.8805E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.71 | mm | 0.00684 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.7028). The
  patent means something else, or the number was misread.
