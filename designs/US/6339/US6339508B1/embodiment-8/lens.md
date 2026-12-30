# Camera lens, 6 elements, 4.51 mm, f/2.8

- lens: US6339508B1/embodiment-8
- source: US6339508B1
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.51
- f_number: 2.8
- half_field_deg: 32.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic optical system". It has 6
elements and one aspheric surface. The focal length is 4.51 mm at f/2.8, with a half field of 32.65
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.224 | 0.8 | 1.48749 / 70.23 | element 1 |
| 2 | 5.801 | 1.07 | air |  |
| 3 | 98.436 | 0.8 | 1.48749 / 70.23 | element 2 |
| 4 | 6.814 | 8.5 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | -1983.367 | 1.54 | 1.762 / 40.1 | element 3 |
| 7 | -9.991 | 1.63 | air |  |
| 8 | 5.507 | 3.34 | 1.60311 / 60.64 | element 4 |
| 9 | -7.643 | 0.8 | 1.80518 / 25.42 | element 5 |
| 10 | 7.395 | 3.15 | air |  |
| 11 | 10.825 | 2.05 | 1.58913 / 61.28 | element 6 |
| 12 | -9.705 | 0.63 | air | asphere |
| 13 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 14 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.8 | air |  |
| 16 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 2.209E-03 | -1.012E-04 | 1.6778E-05 | -7.2348E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.51 | mm | 0.018 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
