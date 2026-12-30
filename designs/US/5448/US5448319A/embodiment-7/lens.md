# Camera lens, 4 elements, 7 mm, f/8

- lens: US5448319A/embodiment-7
- source: US5448319A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 4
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
mounted on vehicles". It has 4 elements and one aspheric surface. The focal length is 7 mm at f/8,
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
| 1 | 7.7055 | 1 | 1.53172 / 48.9 | element 1 |
| 2 | 2.6299 | 1.2 | air | asphere |
| 3 | infinity | 6.7 | 1.8061 / 40.95 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | infinity | 0.6675 | air | stop |
| 6 | 18.3361 | 4.5751 | 1.6968 / 55.52 | element 2 |
| 7 | -7.9655 | 3.2547 | air |  |
| 8 | 24.5187 | 4.8727 | 1.51633 / 64.15 | element 3 |
| 9 | -4.1973 | 1.0148 | 1.80518 / 25.43 | element 4 |
| 10 | -9.8875 | 1 | air |  |
| 11 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 12 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 13 | infinity | 0.6 | air |  |
| 14 | infinity | 1.31 | 1.48749 / 70.2 |  |
| 15 | infinity | 0.999824 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -2.6402E-03 | 2.615E-04 | -1.4781E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table heading prints the image distance behind the last surface as S = 1.
