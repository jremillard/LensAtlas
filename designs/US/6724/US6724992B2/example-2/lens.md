# Zoom viewfinder with a real picture, 54.1 to 13.9 degrees

- lens: US6724992B2/example-2
- source: US6724992B2
- example: Numerical example 2, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.05 to 6.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Canon for a compact camera. Four lens groups make a small picture inside the
camera, prisms turn it upright, and the eyepiece shows it to the eye. The prisms are listed as
blocks of glass, so the light path is unfolded. 6 elements with power, 7 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 27.05 | 1.61 | 10.29 | 1.25 | 1 |
| 2 | 14.25 | 4.21 | 6.23 | 0.79 | 2.92 |
| 3 | 6.95 | 6.81 | 0.7 | 1.48 | 5.17 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.228 | 2.1 | 1.491710 / 57.4 | element 1, asphere |
| 2 | -33.852 | d2 | air |  |
| 3 | -6.542 | 0.8 | 1.583060 / 30.2 | element 2, asphere |
| 4 | 8.699 | d4 | air |  |
| 5 | 11.99 | 1.8 | 1.491710 / 57.4 | element 3 |
| 6 | -19.389 | d6 | air | asphere |
| 7 | 93.632 | 1.5 | 1.491710 / 57.4 | element 4, asphere |
| 8 | -13.129 | d8 | air | asphere |
| 9 | 96.631 | 1.7 | 1.491710 / 57.4 | element 5, asphere |
| 10 | -34.891 | 0.4 | air |  |
| 11 | infinity | 15.26 | 1.570900 / 33.8 | prism, unfolded |
| 12 | infinity | 0.69 | air |  |
| 13 | infinity | 1.76 | air |  |
| 14 | infinity | 24 | 1.570900 / 33.8 | prism, unfolded |
| 15 | infinity | 1 | air |  |
| 16 | 30.128 | 2.35 | 1.491710 / 57.4 | element 6, asphere |
| 17 | -13.366 | 18 | air |  |
| 18 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.38583 | -2.34669E-04 | -3.91147E-06 | -2.57943E-07 | 1.52353E-09 |
| 3 | -4.18977 | -7.24499E-04 | 6.61639E-05 | -1.7696E-06 | -3.0101E-08 |
| 6 | -3.81953 | 5.37338E-04 | 3.17681E-06 | -1.60342E-05 | 9.91925E-08 |
| 7 | -1067.74 | -3.2833E-05 | 2.13339E-05 | 1.57041E-06 | 5.75336E-08 |
| 8 | 2.38081 | -3.47148E-06 | 3.01431E-05 | 5.48117E-07 | 1.19014E-07 |
| 9 | 204.41 | 1.65801E-04 | 0 | 0 | 0 |
| 16 | 0 | -6.80353E-05 | 7.19512E-08 | -1.22641E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| pupil_distance | distance of the pupil of the eye behind the last lens surface |  | 18 | mm | 0.072 | printed | numerical example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant k of the patent is the usual one (0 is a sphere).
- The patent prints 17.0 for the thickness of the lens behind surface 9. It is 1.7: with 17.0 the
  light leaves with about 16 dioptres, with 1.7 it leaves nearly parallel at all three positions
  like in the other examples, and the finder has the length of the others.
- The line of surface 10 is printed twice.
- The text puts two stops in front of the second and the third lens group. Their places are not
  printed. The pupil of the eye is taken as the stop.
- The light leaves with -0.07, -0.06, -0.03 dioptres at the 3 zoom positions, nearly parallel, for
  an object far away. This was calculated and supports the table.
- The angular magnification is not printed. The table gives 0.404, 0.686, 1.376.
- The table was read by an AI from the text of the patent and traced before it was taken.
