# Zoom viewfinder with a real picture, 49.8 to 11.2 degrees

- lens: US6724992B2/example-5
- source: US6724992B2
- example: Numerical example 5, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 24.9 to 5.6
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
- Stop: surface 18.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | half field (deg) | d2 | d5 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 24.9 | 0.72 | 10.37 | 2.76 | 0.85 |
| 2 | 14.4 | 3.66 | 7.11 | 1.62 | 2.31 |
| 3 | 5.6 | 6.59 | 0.5 | 1.14 | 6.46 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.091 | 1.9 | 1.524700 / 56.2 | element 1, asphere |
| 2 | -36.227 | d2 | air |  |
| 3 | infinity | 0.8 | air |  |
| 4 | -6.247 | 0.7 | 1.570900 / 33.8 | element 2, asphere |
| 5 | 7.399 | d5 | air |  |
| 6 | infinity | 0 | air |  |
| 7 | 6.538 | 2 | 1.524700 / 56.2 | element 3 |
| 8 | 63.125 | d8 | air | asphere |
| 9 | 44.427 | 1.4 | 1.524700 / 56.2 | element 4, asphere |
| 10 | -14.397 | d10 | air | asphere |
| 11 | infinity | 19.98 | 1.570900 / 33.8 | prism with a lens face, unfolded |
| 12 | -21 | 0.4 | air |  |
| 13 | infinity | 1 | air |  |
| 14 | infinity | 24 | 1.570900 / 33.8 | prism, unfolded |
| 15 | infinity | 1 | air |  |
| 16 | 30.133 | 2.35 | 1.491710 / 57.4 | element 5, asphere |
| 17 | -13.366 | 15 | air |  |
| 18 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 3.01508 | -1.32689E-04 | -7.41345E-06 |
| 4 | -3.60035 | -3.81956E-04 | 6.21112E-05 |
| 8 | 154.383 | -3.39834E-04 | 1.92417E-05 |
| 9 | -753.943 | -1.75501E-03 | 4.13783E-05 |
| 10 | 5.0314 | -9.18887E-04 | 7.41331E-05 |
| 16 | 0 | -6.705E-05 | -2.311E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| pupil_distance | distance of the pupil of the eye behind the last lens surface |  | 15 | mm | 0.06 | printed | numerical example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant k of the patent is the usual one (0 is a sphere).
- The patent prints 14.0 for the thickness of the lens behind surface 9. It is 1.4: with 14.0 the
  light leaves with 5.5, 4.2 and 1.1 dioptres, with 1.4 it leaves nearly parallel at all three
  positions like in the other examples, and the finder has the length of the others.
- The text puts two stops in front of the second and the third lens group. The plane surfaces 3 and
  6 of the table are probably these stops. The pupil of the eye is taken as the stop.
- The light leaves with -1.11, -1.12, -1.18 dioptres at the 3 zoom positions, nearly parallel, for
  an object far away. This was calculated and supports the table.
- The angular magnification is not printed. The table gives 0.461, 0.742, 1.816.
- The table was read by an AI from the text of the patent and traced before it was taken.
