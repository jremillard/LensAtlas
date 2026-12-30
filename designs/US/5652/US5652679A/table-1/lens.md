# Binocular of mirrors and lenses folded like a Z, 4 times, with a wide field

- lens: US5652679A/table-1
- source: US5652679A
- example: TABLE 1
- type: telescope
- elements: 7
- surfaces: sphere, conic, mirror
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 9
- magnification: 4
- wavelength_um: 0.58756
- reading: AI

## Description

One half of a pair of binoculars that enlarges 4 times. The way of the light is folded like the
letter Z between two mirrors, and part of the lenses is passed more than once, so the instrument is
very short. Only a strip of each lens and mirror is used. The field is wide from left to right and
low from top to bottom. By Optics and Vision Limited, from the patent "Optical systems, telescopes
and binoculars".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Index and Abbe number are taken as at the d line (587.56 nm). The patent does not name the line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 12 mm for drawings.
- Half field: 9 degrees. This is the wide direction, from left to right.
- Image plane: none, the light leaves parallel. The last thickness is the eye relief, and the last
  surface is the pupil of the eye.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | 77.691 | 9.72 | 1.49176 / 57.45 | surface 61 in the patent |
| 2 | sphere | -573.515 | 107.1 | air | surface 62 in the patent |
| 3 | sphere | 248.631 | 16 | 1.65713 / 49.55 | surface 63 in the patent |
| 4 | sphere | -36.314 | 3 | 1.71300 / 53.83 | surface 64 in the patent |
| 5 | sphere | -236.263 | -3 | mirror | surface 65 in the patent |
| 6 | sphere | -36.314 | -16 | 1.65713 / 49.55 | surface 66 in the patent |
| 7 | sphere | 248.631 | -110.1 | air | surface 67 in the patent |
| 8 | sphere | 74.719 | -5 | 1.72825 / 28.41 | surface 68 in the patent |
| 9 | sphere | 105.464 | 5 | mirror | surface 69 in the patent |
| 10 | sphere | 74.719 | 110.1 | air | surface 70 in the patent |
| 11 | sphere | 248.631 | 16 | 1.65713 / 49.55 | surface 71 in the patent |
| 12 | sphere | -36.314 | 3 | 1.71300 / 53.83 | surface 72 in the patent |
| 13 | sphere | -236.263 | 60 | air | surface 73 in the patent |
| 14 | sphere | -129.938 | 20 | 1.49176 / 57.45 | surface 74 in the patent |
| 15 | conic | -44.461 | 0.25 | air | surface 75 in the patent |
| 16 | conic | 30.359 | 20 | 1.49176 / 57.45 | surface 76 in the patent |
| 17 | sphere | -141.178 | 25 | air | surface 77 in the patent |
| 18 | sphere | infinity |  |  | pupil of the eye |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -1.00229 |
| 15 | -0.04036 |
| 16 | -1.17224 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 4 |  | 0.15 | printed | text: "a magnification of x 4" |

## Printed but not compared

- Eye relief: the text says about 25 mm. The pupil of the eye lies 31.2 mm behind the last surface
  if the stop is surface 1.

## Notes

- The table is that of a system with all surfaces on one axis. The light is folded by about 12
  degrees because the bundle runs beside the axis. The patent does not print how far beside it.
- The last thickness is the eye relief of about 25 mm from the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
