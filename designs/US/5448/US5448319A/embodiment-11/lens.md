# Camera lens, 3 elements, 7 mm, f/5.6

- lens: US5448319A/embodiment-11
- source: US5448319A
- example: Embodiment 11, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 5.6
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Optical system for monitor cameras to be
mounted on vehicles". It has 3 elements and 2 aspheric surfaces. The focal length is 7 mm at f/5.6,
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
| 1 | 12.6075 | 0.9327 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 3.2614 | 3.495 | air |  |
| 3 | infinity | 6.72 | 1.51633 / 64.15 |  |
| 4 | infinity | 1 | air |  |
| 5 | infinity | 1.3995 | air | stop |
| 6 | 5.6433 | 2.024 | 1.80518 / 25.43 | element 2 |
| 7 | 3.0491 | 2.5272 | 1.48749 / 70.2 | element 3 |
| 8 | -6.1979 | 8.6927 | air | asphere |
| 9 | infinity | 4.53 | 1.54771 / 62.83 |  |
| 10 | infinity | 0.8 | 1.5242 / 70.2 |  |
| 11 | infinity | 1.000136 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 9.5419E-04 | 4.6297E-06 | 4.0011E-07 |
| 8 | 0 | 1.617E-04 | -2.8453E-05 | -6.9306E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.051 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table heading prints the image distance behind the last surface as S = 1.
