# Zoom viewfinder with a real picture, 48.5 to 13 degrees

- lens: US6724992B2/example-3
- source: US6724992B2
- example: Numerical example 3, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 24.25 to 6.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Canon for a compact camera. Four lens groups make a small picture inside the
camera, prisms turn it upright, and the eyepiece shows it to the eye. The prisms are listed as
blocks of glass, so the light path is unfolded. 6 elements with power, 5 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 24.25 | 1.62 | 10.14 | 1.05 | 1 |
| 2 | 13.55 | 3.95 | 6.29 | 1.08 | 2.49 |
| 3 | 6.5 | 6.28 | 0.7 | 2.1 | 4.73 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.07 | 2.1 | 1.491710 / 57.4 | element 1, asphere |
| 2 | -19.767 | d2 | air |  |
| 3 | -6.117 | 0.8 | 1.583060 / 30.2 | element 2, asphere |
| 4 | 9.113 | d4 | air |  |
| 5 | 7.448 | 2.3 | 1.487490 / 70.2 | element 3 |
| 6 | -19.201 | d6 | air |  |
| 7 | -3572.429 | 1.5 | 1.491710 / 57.4 | element 4, asphere |
| 8 | -17.723 | d8 | air | asphere |
| 9 | infinity | 18.96 | 1.570900 / 33.8 | prism with a lens face, unfolded |
| 10 | -21 | 1.4 | air |  |
| 11 | infinity | 0.96 | air |  |
| 12 | infinity | 24 | 1.570900 / 33.8 | prism, unfolded |
| 13 | infinity | 1 | air |  |
| 14 | 30.128 | 2.35 | 1.491710 / 57.4 | element 5, asphere |
| 15 | -13.366 | 15 | air |  |
| 16 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.87936 | -1.97173E-04 | -1.01428E-05 | 3.2819E-07 | -6.80013E-09 |
| 3 | -4.18977 | -7.24499E-04 | 6.61639E-05 | -1.7696E-06 | -3.0101E-08 |
| 7 | -63315900000000 | -6.42896E-04 | -7.05196E-06 | -3.9937E-08 | 1.14261E-07 |
| 8 | -3.10318 | 3.23296E-04 | -6.7532E-06 | 5.48117E-07 | 1.19014E-07 |
| 14 | 0 | -6.80353E-05 | 7.19512E-08 | -1.22641E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| pupil_distance | distance of the pupil of the eye behind the last lens surface |  | 15 | mm | 0.06 | printed | numerical example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant k of the patent is the usual one (0 is a sphere).
- The text puts two stops in front of the second and the third lens group. Their places are not
  printed. The pupil of the eye is taken as the stop.
- The light leaves with 0.92, 0.92, 0.89 dioptres at the 3 zoom positions, nearly parallel, for an
  object far away. This was calculated and supports the table.
- The angular magnification is not printed. The table gives 0.438, 0.743, 1.549.
- The table was read by an AI from the text of the patent and traced before it was taken.
