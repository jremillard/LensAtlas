# Camera lens, 5 elements, 7 mm, f/4

- lens: US5448319A/embodiment-5
- source: US5448319A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 4
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Optical system for monitor cameras to be
mounted on vehicles". It has 5 elements and one aspheric surface. The focal length is 7 mm at f/4,
with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.0174 | 1 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 2.6323 | 1.2006 | air |  |
| 3 | infinity | 6.7 | 1.8061 / 40.95 |  |
| 4 | infinity | 0.55 | air | stop |
| 5 | -28.1871 | 4.3298 | 1.51633 / 64.15 | element 2 |
| 6 | -6.0338 | 2.7713 | air |  |
| 7 | 30.2102 | 3 | 1.51633 / 64.15 | element 3 |
| 8 | -12.7211 | 0.2 | air |  |
| 9 | 26.8942 | 4 | 1.51633 / 64.15 | element 4 |
| 10 | -6.6346 | 1.5 | 1.80518 / 25.43 | element 5 |
| 11 | -28.4755 | 2.217 | air |  |
| 12 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 13 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 14 | infinity | 0.6 | air |  |
| 15 | infinity | 1.31 | 1.48749 / 70.2 |  |
| 16 | infinity | 0.999673 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.1857E-03 | 2.7076E-05 | 1.0215E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table heading prints the image distance behind the last surface as S = 1.
