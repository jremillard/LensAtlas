# Zoom viewfinder, angular magnification 0.409 to 0.898

- lens: US5917650A/embodiment-3
- source: US5917650A
- example: Embodiment 3 in text.md
- type: viewfinder
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.1 to 11.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Samsung Aerospace Industries, Ltd.: the eye looks through it and sees the scene
0.409 to 0.898 times as large as without it. The patent's title is "Variable magnification finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.6 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d3 | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 0.409 | 27.1 | 3.4 | 17.962 | 15.495 |
| 2 | 0.571 | 13.9 | 8.103 | 8.946 | 19.809 |
| 3 | 0.898 | 11.85 | 6.906 | 2.665 | 27.285 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.632 | 1.75 | 1.78742 / 25.7 | element 1 |
| 2 | -282.368 | 0.8 | 1.48749 / 70.4 | element 2 |
| 3 | 9.88 | d3 | air |  |
| 4 | -22.748 | 2.24 | 1.492 / 57.4 | element 3 |
| 5 | 51.113 | d5 | air | asphere |
| 6 | 14.78 | 0.04 | 1.492 / 57.4 | element 4, asphere |
| 7 | 17.129 | 5 | 1.5168 / 64.2 | element 5 |
| 8 | -7.707 | 1.27 | 1.84666 / 23.8 | element 6 |
| 9 | -11.169 | d9 | air |  |
| 10 | 13.171 | 4.5 | 1.492 / 57.4 | element 7, asphere |
| 11 | 30.402 | 5.13 | air |  |
| 12 | infinity | 26.4 | 1.5168 / 64.2 | element 8 |
| 13 | infinity | 2.2 | air |  |
| 14 | 30.292 | 4.47 | 1.67003 / 47.2 | element 9 |
| 15 | -8.184 | 1 | 1.74077 / 27.8 | element 10 |
| 16 | -24.237 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -106.26751 | -2.6040794E-04 | 1.0436942E-05 | -7.1756008E-07 | 9.4420121E-09 |
| 6 | -7.7322103 | 6.7306393E-05 | 2.4471809E-06 | -1.7205113E-07 | 3.0000187E-09 |
| 10 | -0.21656963 | -1.8566387E-04 | 1.5810196E-05 | -8.6883071E-07 | 1.2740654E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 19 mm behind the last surface | 0.409 |  | 0.0082 | printed | Embodiment 3 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 19 mm behind the last surface | 0.898 |  | 0.018 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness of the table is taken as the distance to the pupil of the eye.
- The table prints r9 = 11.169. With -11.169 the light leaves parallel at all positions and the
  printed magnifications come out, so the minus sign is added.
- Damaged numbers in the text of the aspheric table: K of surface 6 "-0.77322103E" has lost its
  exponent (-7.7322103 keeps the pencils sharp); A4 of surface 5 is printed "E-13", read as E-3; A10
  of surface 6 is printed "0.3000e187E-8", read as 0.30000187E-8.
- The heading "ninth surface" of the aspheric table means the lens behind the third group, which is
  surface 10 in this table.
- The light leaves with 0.0, 0.0, 0.1 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
