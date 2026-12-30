# Zoom viewfinder with a real picture, 49.6 to 15.7 degrees

- lens: US6724992B2/example-6
- source: US6724992B2
- example: Numerical example 6, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 24.8 to 7.85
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
- Stop: surface 19.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | half field (deg) | d2 | d5 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 24.8 | 1.2 | 9.13 | 1.97 | 0.7 |
| 2 | 15.9 | 2.58 | 6.22 | 2.18 | 2.02 |
| 3 | 7.85 | 3.96 | 1.12 | 1.2 | 6.73 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.3 | 2.1 | 1.491710 / 57.4 | element 1, asphere |
| 2 | -24.7 | d2 | air |  |
| 3 | infinity | 0.8 | air |  |
| 4 | -5.65 | 0.8 | 1.583060 / 30.2 | element 2, asphere |
| 5 | 8.5 | d5 | air |  |
| 6 | infinity | 0 | air |  |
| 7 | 8.2 | 2 | 1.491710 / 57.4 | element 3, asphere |
| 8 | -88.2 | d8 | air |  |
| 9 | 24.84 | 1.8 | 1.491710 / 57.4 | element 4 |
| 10 | -11.34 | d10 | air | asphere |
| 11 | infinity | 18.96 | 1.570900 / 33.8 | prism with a lens face, unfolded |
| 12 | -21 | 0.4 | air |  |
| 13 | infinity | 1 | air |  |
| 14 | infinity | 24 | 1.516330 / 64.2 | prism, unfolded |
| 15 | infinity | 0 | air |  |
| 16 | infinity | 1 | air |  |
| 17 | 31.853 | 2.15 | 1.4917100 / 57.4 | element 5, asphere |
| 18 | -13.567 | 15 | air |  |
| 19 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -5.291E-05 | -8.297E-07 | 0 |
| 4 | 0 | 1.903E-03 | 4.24E-07 | 0 |
| 7 | 0 | -1.887E-04 | 6.498E-06 | 0 |
| 10 | 0 | 7.599E-04 | -2.777E-06 | 4.031E-07 |
| 17 | 0 | -5.417E-05 | -7.973E-07 | 1.24E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| pupil_distance | distance of the pupil of the eye behind the last lens surface |  | 15 | mm | 0.06 | printed | numerical example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant k of the patent is the usual one (0 is a sphere).
- The text puts two stops in front of the second and the third lens group. The plane surfaces 3 and
  6 of the table are probably these stops. The pupil of the eye is taken as the stop.
- The light leaves with -1.10, -1.09, -1.07 dioptres at the 3 zoom positions, nearly parallel, for
  an object far away. This was calculated and supports the table.
- The angular magnification is not printed. The table gives 0.461, 0.652, 1.282.
- The table was read by an AI from the text of the patent and traced before it was taken.
