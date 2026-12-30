# Miniature camera lens, 3 elements, 0.94 mm

- lens: US12535657B2/table-3
- source: US12535657B2
- example: Table 3, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.94
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 0.94 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 450 from surface 1.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.1899 | 0.5272 | 1.55 / 56.1 | element 1, asphere |
| 2 | -5.1775 | 0.8942 | air | asphere |
| 3 | infinity | 0.0091 | air | stop in the patent, stop |
| 4 | 2.9022 | 1.0572 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -0.5157 | 0.1 | air | 4 in the patent, asphere |
| 6 | 1.4542 | 0.2334 | 1.68 / 19.2 | 5 in the patent, element 3, asphere |
| 7 | 0.6422 | 0.4815 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.52 / 64.2 | 7 in the patent |
| 9 | infinity | 0.3434 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A14 | A16 | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10.3514 | 3.7897E-01 | -3.4393E-01 | 2.8254E+00 | -1.2464E+00 | 3.9266E-01 | -8.6142E-02 | 1.2487E-02 |
| 2 | 27.7371 | 1.0372E+00 | -1.647E+00 | 3.7674E+04 | -1.5373E+05 | 3.2058E+05 | -4.0812E+05 | 3.1981E+05 |
| 4 | 34.4285 | 3.0879E+00 | -1.2108E+03 | 0 | 0 | 0 | 0 | 0 |
| 5 | -1.4624 | 6.3671E-01 | 2.08E+01 | -1.7206E+07 | 1.0159E+08 | -3.5331E+08 | 7.8376E+08 | -1.0943E+09 |
| 6 | -55.2403 | 1.4734E+00 | -1.9156E+01 | 1.3913E+07 | -3.9046E+07 | 7.827E+07 | -1.0945E+08 | 1.0145E+08 |
| 7 | -3.9906 | -5.6084E-01 | -1.07E+01 | -1.2568E+05 | 1.8674E+05 | -2.0214E+05 | 1.5472E+05 | -7.9228E+04 |

| surface | A28 | A30 |
|---|---|---|
| 1 | -1.0733E-03 | 4.1319E-05 |
| 2 | -1.4225E+05 | 2.755E+04 |
| 4 | 0 | 0 |
| 5 | 8.8003E+08 | -3.116E+08 |
| 6 | -5.6003E+07 | 1.3936E+07 |
| 7 | 2.4316E+04 | -3.3774E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.94 | mm | 0.006 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
