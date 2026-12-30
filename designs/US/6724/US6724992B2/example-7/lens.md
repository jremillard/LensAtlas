# Zoom viewfinder with a real picture, 59 to 28.5 degrees

- lens: US6724992B2/example-7
- source: US6724992B2
- example: Numerical example 7, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 29.5 to 14.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Canon for a compact camera. Four lens groups make a small picture inside the
camera, prisms turn it upright, and the eyepiece shows it to the eye. The prisms are listed as
blocks of glass, so the light path is unfolded. 6 elements with power, 8 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | half field (deg) | d3 | d6 | d9 | d12 |
|---|---|---|---|---|---|
| 1 | 29.5 | 1.05 | 4.88 | 0.57 | 0.5 |
| 2 | 22.65 | 1.41 | 2.79 | 1.3 | 1.5 |
| 3 | 14.25 | 2.26 | 0.25 | 0.96 | 3.53 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.714 | 1.8 | 1.491710 / 57.4 | element 1, asphere |
| 2 | -7.177 | 0 | air | asphere |
| 3 | infinity | d3 | air |  |
| 4 | -4.489 | 0.8 | 1.583060 / 30.2 | element 2, asphere |
| 5 | 8.497 | 0.25 | air | asphere |
| 6 | infinity | d6 | air |  |
| 7 | 14.869 | 1.1 | 1.491710 / 57.4 | element 3, asphere |
| 8 | -76.459 | 0 | air |  |
| 9 | infinity | d9 | air |  |
| 10 | infinity | 0 | air |  |
| 11 | 10.736 | 2.5 | 1.491710 / 57.4 | element 4, asphere |
| 12 | -5.629 | d12 | air | asphere |
| 13 | infinity | 14.68 | 1.570900 / 33.8 | prism with a lens face, unfolded |
| 14 | -19 | 0.5 | air |  |
| 15 | infinity | 1 | air |  |
| 16 | infinity | 24 | 1.570900 / 33.8 | prism, unfolded |
| 17 | infinity | 0 | air |  |
| 18 | infinity | 0.42 | air |  |
| 19 | 27.633 | 2.35 | 1.491710 / 57.4 | element 5, asphere |
| 20 | -13.366 | 15 | air |  |
| 21 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.73829E-04 | 1.84069E-05 | -2.46096E-06 | 2.61857E-08 |
| 2 | -7.11313 | -4.56402E-05 | -1.48987E-05 | 0 | 0 |
| 4 | -3.8596 | 4.4042E-03 | -2.59121E-03 | 5.16464E-04 | -3.35549E-05 |
| 5 | -3.76271 | 2.76606E-03 | -5.68207E-04 | -1.06891E-04 | 3.293094E-05 |
| 7 | 15.9677 | -5.0701E-04 | -1.51211E-05 | -1.2678E-05 | 5.05794E-07 |
| 11 | 1.75504 | -1.76532E-03 | -9.6321E-07 | -6.73506E-07 | -1.5935E-07 |
| 12 | 0.167987 | 8.34855E-04 | -6.61668E-05 | 5.03014E-06 | -3.24323E-07 |
| 19 | 0.10253 | -8.46894E-05 | -2.01808E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| pupil_distance | distance of the pupil of the eye behind the last lens surface |  | 15 | mm | 0.06 | printed | numerical example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant k of the patent is the usual one (0 is a sphere).
- The text puts two stops in front of the second and the third lens group. Their places are not
  printed. The pupil of the eye is taken as the stop.
- The light leaves with -0.94, -0.94, -0.94 dioptres at the 3 zoom positions, nearly parallel, for
  an object far away. This was calculated and supports the table.
- The angular magnification is not printed. The table gives 0.358, 0.447, 0.693.
- The table was read by an AI from the text of the patent and traced before it was taken.
