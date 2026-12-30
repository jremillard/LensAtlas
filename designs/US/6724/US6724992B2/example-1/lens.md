# Zoom viewfinder with a real picture, 51 to 13 degrees

- lens: US6724992B2/example-1
- source: US6724992B2
- example: Numerical example 1, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.5 to 6.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Canon for a compact camera. Four lens groups make a small picture inside the
camera, prisms turn it upright, and the eyepiece shows it to the eye. The prisms are listed as
blocks of glass, so the light path is unfolded. 6 elements with power, 6 aspheric surfaces.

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
| 1 | 25.5 | 1.64 | 9.92 | 1.24 | 1 |
| 2 | 13.9 | 4.13 | 6.2 | 0.89 | 2.58 |
| 3 | 6.5 | 6.61 | 0.71 | 2.07 | 4.41 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.295 | 2.1 | 1.491710 / 57.4 | element 1, asphere |
| 2 | -28.796 | d2 | air |  |
| 3 | -6.097 | 0.8 | 1.583060 / 30.2 | element 2, asphere |
| 4 | 8.481 | d4 | air |  |
| 5 | 8.568 | 2.3 | 1.491710 / 57.4 | element 3 |
| 6 | -13.897 | d6 | air | asphere |
| 7 | 122.51 | 1.5 | 1.491710 / 57.4 | element 4, asphere |
| 8 | -20.7 | d8 | air | asphere |
| 9 | infinity | 18.96 | 1.570900 / 33.8 | prism with a lens face, unfolded |
| 10 | -21 | 0.1 | air |  |
| 11 | infinity | 1.8 | air |  |
| 12 | infinity | 24 | 1.570900 / 33.8 | prism, unfolded |
| 13 | infinity | 1 | air |  |
| 14 | 30.128 | 2.35 | 1.491710 / 57.4 | element 5, asphere |
| 15 | -13.366 | 15 | air |  |
| 16 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.13659 | -2.80462E-04 | -1.67779E-06 | -2.3495E-07 | 5.85222E-10 |
| 3 | -4.18977 | -7.24499E-04 | 6.61639E-05 | -1.7696E-06 | -3.0101E-08 |
| 6 | -9.08894 | -1.05174E-05 | 6.08308E-06 | -1.11651E-07 | 3.20774E-08 |
| 7 | -4029.12 | -1.33794E-04 | 3.10985E-05 | 1.47836E-06 | 4.770604E-08 |
| 8 | 4.91884 | 1.26436E-04 | 4.21859E-05 | 5.48117E-07 | 1.19014E-07 |
| 14 | 0 | -6.80353E-05 | 7.19512E-08 | -1.22641E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| pupil_distance | distance of the pupil of the eye behind the last lens surface |  | 15 | mm | 0.06 | printed | numerical example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant k of the patent is the usual one (0 is a sphere).
- The text puts two stops in front of the second and the third lens group. Their places are not
  printed. The pupil of the eye is taken as the stop.
- The light leaves with 0.07, 0.06, 0.08 dioptres at the 3 zoom positions, nearly parallel, for an
  object far away. This was calculated and supports the table.
- The angular magnification is not printed. The table gives 0.451, 0.755, 1.574.
- The table was read by an AI from the text of the patent and traced before it was taken.
