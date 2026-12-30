# Wide-angle lens, 5 elements, 2.23 mm

- lens: US11226471B2/embodiment-3
- source: US11226471B2
- example: Embodiment 3, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.23
- f_number: not given
- half_field_deg: 57.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.23 mm, with a half field of 57.9 degrees.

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
- Half field: 57.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.675 | 0.4997 | 1.53 / 55.8 | element 1, asphere |
| 2 | 2.6353 | 0.9039 | air | asphere |
| 3 | infinity | 0.05 | air | stop in the patent, stop |
| 4 | 6.6892 | 1.4936 | 1.62 / 23.5 | 3 in the patent, element 2, asphere |
| 5 | -2.7068 | 0.2717 | air | 4 in the patent, asphere |
| 6 | 4.0625 | 0.3678 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | 2.708 | 0.5451 | air | 6 in the patent, asphere |
| 8 | 9.4532 | 1.1391 | 1.62 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | -3.5515 | 0.1074 | air | 8 in the patent, asphere |
| 10 | 2.4628 | 0.9017 | 1.53 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | 2.4567 | 0.555 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.7942 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.0104E-01 | -7.5686E-02 | 4.6954E-02 | -2.0524E-02 | 5.6172E-03 | -8.4995E-04 | 5.3751E-05 |
| 2 | 0 | 1.5784E-01 | -1.2188E-01 | 1.77E-01 | -1.7882E-01 | 1.1239E-01 | -3.5806E-02 | 4.5041E-03 |
| 4 | 0 | 1.6458E-03 | -3.0232E-02 | 4.4231E-02 | -3.0942E-02 | 8.1222E-03 | 2.4475E-04 | -3.1358E-04 |
| 5 | 0 | 8.414E-03 | -3.2979E-03 | -8.9285E-04 | 5.16E-04 | -6.4042E-04 | 2.8798E-04 | -4.341E-05 |
| 6 | 0 | -1.9357E-02 | 9.1354E-03 | -1.6958E-03 | -3.0318E-05 | -8.4134E-06 | 9.1002E-06 | -7.9786E-07 |
| 7 | 0 | -2.1365E-02 | -1.9303E-02 | 1.4527E-02 | -5.2248E-03 | 9.2924E-04 | -8.4048E-05 | 3.1848E-06 |
| 8 | 0 | 6.7095E-02 | -4.3791E-02 | 1.7322E-02 | -5.5388E-03 | 1.0094E-03 | -8.54E-05 | 1.8279E-06 |
| 9 | 0 | 1.2311E-01 | -1.1135E-01 | 6.352E-02 | -2.3843E-02 | 5.4202E-03 | -6.6174E-04 | 3.3489E-05 |
| 10 | 0 | 6.6044E-02 | -1.0506E-01 | 6.1482E-02 | -3.1293E-02 | 1.0155E-02 | -1.6932E-03 | 1.104E-04 |
| 11 | 0 | 8.4803E-03 | -1.2274E-02 | -1.493E-02 | 8.686E-03 | -1.947E-03 | 2.0546E-04 | -8.7448E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.23 | mm | 0.00892 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
