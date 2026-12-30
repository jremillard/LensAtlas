# Binocular of mirrors and lenses folded like a Z, 10 times, with a wide field

- lens: US5652679A/table-2
- source: US5652679A
- example: TABLE 2
- type: telescope
- elements: 9
- surfaces: sphere, even asphere, conic, mirror
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 4
- magnification: 10
- wavelength_um: 0.58756
- reading: AI

## Description

One half of a pair of binoculars that enlarges 10 times. The way of the light is folded like the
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
  of 30 mm for drawings.
- Half field: 4 degrees. This is the wide direction, from left to right.
- Image plane: none, the light leaves parallel. The last thickness is the eye relief, and the last
  surface is the pupil of the eye.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 105.82 | 9.72 | 1.49176 / 57.45 | surface 81 in the patent |
| 2 | sphere | -219.202 | 105 | air | surface 82 in the patent |
| 3 | sphere | 107.666 | 10 | 1.67269 / 32.21 | surface 83 in the patent |
| 4 | sphere | -39.19 | 3 | 1.71300 / 53.83 | surface 84 in the patent |
| 5 | sphere | -471.032 | -3 | mirror | surface 85 in the patent |
| 6 | sphere | -39.19 | -10 | 1.67269 / 32.21 | surface 86 in the patent |
| 7 | sphere | 107.666 | -108 | air | surface 87 in the patent |
| 8 | sphere | 73.975 | -5 | 1.72824 / 28.41 | surface 88 in the patent |
| 9 | sphere | 99.256 | 5 | mirror | surface 89 in the patent |
| 10 | sphere | 73.975 | 108 | air | surface 90 in the patent |
| 11 | sphere | 107.666 | 10 | 1.67269 / 32.21 | surface 91 in the patent |
| 12 | sphere | -39.19 | 3 | 1.71300 / 53.83 | surface 92 in the patent |
| 13 | sphere | -471.032 | 3 | 1.51680 / 64.17 | surface 93 in the patent |
| 14 | sphere | 20.627 | 80 | air | surface 94 in the patent |
| 15 | conic | 56.398 | 16 | 1.49176 / 57.45 | surface 95 in the patent |
| 16 | sphere | -117.855 | 0.25 | air | surface 96 in the patent |
| 17 | conic | 56.398 | 16 | 1.49176 / 57.45 | surface 97 in the patent |
| 18 | sphere | -117.855 | 0.25 | air | surface 98 in the patent |
| 19 | sphere | 37.638 | 12 | 1.49176 / 57.45 | surface 99 in the patent |
| 20 | sphere | 350.631 | 26 | air | surface 100 in the patent |
| 21 | sphere | infinity |  |  | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 1 | -2.24327 | -2.022E-11 |
| 15 | -6.24301 | 0 |
| 17 | -6.24301 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 10 |  | 0.1 | printed | text: "a magnification of x 10" |

## Printed but not compared

- Eye relief: the text says about 26 mm. The pupil of the eye lies 23.6 mm behind the last surface
  if the stop is surface 1.

## Notes

- The table is that of a system with all surfaces on one axis. The light is folded by about 14 and 7
  degrees because the bundle runs beside the axis. The patent does not print how far beside it.
- The last thickness is the eye relief of about 26 mm from the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
