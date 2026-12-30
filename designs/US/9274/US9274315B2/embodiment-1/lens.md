# Miniature camera lens, 6 elements, 7.28 mm, f/1.88

- lens: US9274315B2/embodiment-1
- source: US9274315B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.28
- f_number: 1.88
- half_field_deg: 33.73
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
electronic apparatus including the same". It has 6 elements and 12 aspheric surfaces. The focal
length is 7.28 mm at f/1.88, with a half field of 33.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.02 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 3.579 | 1.182 | 1.531 / 55.75 | element 1, asphere |
| 3 | -257.005 | 0.04 | air | asphere |
| 4 | infinity | 0.007 | air |  |
| 5 | infinity | 0.033 | air |  |
| 6 | 512.123 | 1 | 1.531 / 55.75 | element 2, asphere |
| 7 | -18.705 | 0.186 | air | asphere |
| 8 | -18.937 | 0.45 | 1.633 / 23.36 | element 3, asphere |
| 9 | 7.032 | 0.264 | air | asphere |
| 10 | 8.879 | 0.778 | 1.633 / 23.36 | element 4, asphere |
| 11 | 11.078 | 0.542 | air | asphere |
| 12 | -24.499 | 1.758 | 1.531 / 55.75 | element 5, asphere |
| 13 | -1.664 | 0.202 | air | asphere |
| 14 | infinity | 0 | air |  |
| 15 | -15.381 | 1 | 1.531 / 55.75 | element 6, asphere |
| 16 | 1.749 | 0.558 | air | asphere |
| 17 | infinity | 0.5 | 1.517 / 64.2 |  |
| 18 | infinity | 1.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -6.1278E-04 | -1.5982E-04 | -7.7128E-05 | 2.245E-05 | -4.8753E-06 |
| 3 | 0 | 6.343E-03 | -3.7644E-03 | 7.4794E-04 | -2.6608E-05 | 0 |
| 6 | 0 | 6.343E-03 | -3.7644E-03 | 7.4794E-04 | -2.6608E-05 | 0 |
| 7 | 0 | -7.7204E-03 | -3.2185E-03 | 4.8381E-04 | -1.2022E-05 | 0 |
| 8 | 0 | -6.7565E-03 | -3.6546E-03 | 3.9967E-04 | 2.3469E-05 | 6.3768E-06 |
| 9 | 0 | 6.343E-03 | -2.0212E-03 | 7.6024E-04 | -2.0097E-04 | 2.5248E-05 |
| 10 | 0 | -2.0939E-03 | -7.4096E-06 | -1.1555E-05 | -7.0384E-06 | 1.2354E-07 |
| 11 | 0 | -4.4975E-03 | -3.112E-04 | -5.6572E-05 | -7.3479E-06 | 0 |
| 12 | 0 | 5.536E-04 | -3.5033E-03 | 6.4474E-04 | -8.0283E-05 | 0 |
| 13 | -4.8889 | -2.9802E-02 | 8.6816E-03 | -1.9996E-03 | 2.5765E-04 | -1.2165E-05 |
| 15 | 0 | -2.0052E-02 | 2.479E-03 | -4.6585E-05 | -6.3522E-06 | 2.6544E-07 |
| 16 | -6.8214 | -1.1479E-02 | 1.3131E-03 | -9.603E-05 | 3.4654E-06 | -4.9424E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.28 | mm | 0.0291 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
