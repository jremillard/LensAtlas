# Camera lens, 3 elements, 1 mm, f/5.6

- lens: US6775072B2/table-3
- source: US6775072B2
- example: Table 3, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single-focus lens". It has 3 elements
and one aspheric surface. The focal length is 1 mm at f/5.6, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.3802 | 0.287 | 1.58362 / 30.2 | element 1 |
| 2 | -0.4294 | 0.378 | air |  |
| 3 | -36.2435 | 0.634 | 1.43875 / 95 | element 2 |
| 4 | -0.523 | 0.181 | air | asphere |
| 5 | -1.6085 | 0.272 | 1.58362 / 30.2 | element 3 |
| 6 | -2.2493 | 0.711 | air |  |
| 7 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.004552 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | 0 | 4E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
