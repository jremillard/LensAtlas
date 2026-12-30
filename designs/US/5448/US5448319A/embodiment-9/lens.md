# Camera lens, 3 elements, 7 mm, f/8

- lens: US5448319A/embodiment-9
- source: US5448319A
- example: Embodiment 9, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Optical system for monitor cameras to be
mounted on vehicles". It has 3 elements and 2 aspheric surfaces. The focal length is 7 mm at f/8,
with a half field of 31 degrees.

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
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.6583 | 1.1242 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 3.341 | 3.3199 | air |  |
| 3 | infinity | 6.8 | 1.51633 / 64.15 |  |
| 4 | infinity | 1 | air |  |
| 5 | infinity | 0.6968 | air | stop |
| 6 | 6.1028 | 2.6923 | 1.80518 / 25.43 | element 2 |
| 7 | 2.2505 | 2.4463 | 1.60342 / 38.01 | element 3 |
| 8 | -6.721 | 5.5492 | air | asphere |
| 9 | infinity | 4.53 | 1.54771 / 62.83 |  |
| 10 | infinity | 0.8 | 1.5242 / 70.2 |  |
| 11 | infinity | 1.00013 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 5.7683E-04 | 1.3353E-05 | 6.1032E-07 |
| 8 | 0 | -7.601E-04 | -1.9291E-04 | -5.1452E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table heading prints the image distance behind the last surface as S = 1.
