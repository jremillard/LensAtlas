# Miniature camera lens, 4 elements, 1.07 mm

- lens: US11199699B2/table-13
- source: US11199699B2
- example: Table 13, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.07
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.07 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.9708 | 1 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.4743 | 2.4927 | air | asphere |
| 3 | -321.7928 | 0.559 | 1.62 / 23.5 | element 2, asphere |
| 4 | 7.354 | 0.757 | air | asphere |
| 5 | infinity | 0.3126 | air | stop in the patent, stop |
| 6 | 11.2834 | 1.6928 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -2.0655 | 0.5199 | air | 6 in the patent, asphere |
| 8 | 4.1947 | 1.9998 | 1.62 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | -6.0219 | 1.5488 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.2 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.663 | 2.1384E-03 | -2.2186E-04 | 1.6081E-05 | -7.2246E-07 | 1.9544E-08 | -2.9176E-10 | 1.8335E-12 |
| 2 | -1.819 | 4.9694E-02 | -1.8166E-02 | 1.0744E-02 | -4.0936E-03 | 8.7618E-04 | -9.6852E-05 | 4.2168E-06 |
| 3 | 0 | 3.0641E-03 | 6.057E-03 | 5.2056E-03 | -6.4292E-03 | 2.7779E-03 | -5.6026E-04 | 4.2898E-05 |
| 4 | 0 | 4.147E-02 | 5.4833E-02 | -1.5873E-01 | 3.7294E-01 | -4.2781E-01 | 2.4066E-01 | -5.1376E-02 |
| 6 | 0.5069 | -7.3072E-03 | 1.4736E-02 | -3.1459E-02 | 3.168E-02 | -1.6989E-02 | 4.697E-03 | -5.272E-04 |
| 7 | -0.3625 | 6.5842E-03 | -1.0501E-02 | 1.0133E-02 | -6.6365E-03 | 2.3348E-03 | -4.1229E-04 | 2.8803E-05 |
| 8 | -0.4314 | 6.2176E-03 | -6.746E-04 | 7.0277E-05 | -1.1874E-05 | -1.4441E-06 | 8.0554E-07 | -6.5654E-08 |
| 9 | 0 | 2.482E-02 | -4.31E-04 | 9.1191E-05 | 1.2726E-04 | -9.616E-05 | 1.9715E-05 | -1.3048E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.07 | mm | 0.006 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
