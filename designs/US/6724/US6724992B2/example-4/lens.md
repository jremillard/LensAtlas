# Zoom viewfinder with a real picture, 49.8 to 13.2 degrees

- lens: US6724992B2/example-4
- source: US6724992B2
- example: Numerical example 4, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 24.9 to 6.6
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
| 1 | 24.9 | 1.75 | 7.59 | 1.07 | 1.06 |
| 2 | 13.95 | 4.91 | 5.05 | 0.53 | 2.31 |
| 3 | 6.6 | 7.74 | 0.7 | 0.81 | 4.55 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.979 | 2.1 | 1.491710 / 57.4 | element 1, asphere |
| 2 | -29.078 | d2 | air |  |
| 3 | -4.897 | 0.8 | 1.524700 / 56.2 | element 2, asphere |
| 4 | 7.004 | d4 | air |  |
| 5 | 8.36 | 2.3 | 1.491710 / 57.4 | element 3 |
| 6 | -14.307 | d6 | air | asphere |
| 7 | 84.135 | 1.5 | 1.491710 / 57.4 | element 4, asphere |
| 8 | -13.29 | d8 | air | asphere |
| 9 | infinity | 18.96 | 1.570900 / 33.8 | prism with a lens face, unfolded |
| 10 | -21 | 0.1 | air |  |
| 11 | infinity | 1 | air |  |
| 12 | infinity | 24 | 1.570900 / 33.8 | prism, unfolded |
| 13 | infinity | 1 | air |  |
| 14 | 30.128 | 2.35 | 1.491710 / 57.4 | element 5, asphere |
| 15 | -13.366 | 15 | air |  |
| 16 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.69518 | -2.78572E-04 | -6.07861E-06 | -5.30972E-08 | 5.41635E-10 |
| 3 | -4.18977 | -9.29112E-04 | 6.02684E-05 | 4.76416E-06 | -3.0101E-08 |
| 6 | -6.81309 | 1.00261E-04 | 4.03944E-06 | 1.24993E-07 | 1.63045E-08 |
| 7 | -4168.61 | -3.98324E-04 | 7.02564E-05 | -1.08825E-06 | 4.76967E-08 |
| 8 | 3.29122 | -1.80395E-04 | 1.15839E-04 | -3.40217E-06 | 1.19014E-07 |
| 14 | 0 | -6.80353E-05 | 7.19512E-08 | -1.22641E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| pupil_distance | distance of the pupil of the eye behind the last lens surface |  | 15 | mm | 0.06 | printed | numerical example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant k of the patent is the usual one (0 is a sphere).
- Unlike the other examples, the total length changes with the zoom position (65.58, 66.91 and 67.91
  mm).
- The text puts two stops in front of the second and the third lens group. Their places are not
  printed. The pupil of the eye is taken as the stop.
- The light leaves with -1.80, -1.67, -1.03 dioptres at the 3 zoom positions, nearly parallel, for
  an object far away. This was calculated and supports the table.
- The angular magnification is not printed. The table gives 0.472, 0.760, 1.550.
- The table was read by an AI from the text of the patent and traced before it was taken.
