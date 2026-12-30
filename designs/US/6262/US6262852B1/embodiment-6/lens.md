# Zoom viewfinder, angular magnification 0.4 to 1.06

- lens: US6262852B1/embodiment-6
- source: US6262852B1
- example: Embodiment 6, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.06 times as large as without
it. The patent's title is "Real image mode finder and camera using the same". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 14.
- Aperture: 5 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.4 | 25.2 | 8.0036 | 2.871 | 0.8207 |
| 2 | not given | not given | 3.6195 | 3.9069 | 4.1653 |
| 3 | 1.06 | 9 | 0.7022 | 0.7 | 10.2927 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.0864 | 0.8 | 1.58423 / 30.49 |  |
| 2 | 9.695 | d2 | air | asphere |
| 3 | 7.2393 | 1.7085 | 1.49241 / 57.66 | asphere |
| 4 | -20.27 | d4 | air |  |
| 5 | 17.4984 | 1.339 | 1.49241 / 57.66 |  |
| 6 | -21.3327 | d6 | air | asphere |
| 7 | -38.0436 | 14.4 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 10.6 | 26.3965 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.7598 | air |  |
| 12 | 13.0627 | 2.221 | 1.49241 / 57.66 | asphere |
| 13 | -35.3287 | 17.3 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -6.703 | 1.5167E-04 | 1.0344E-04 | -1.0703E-05 | 2.2063E-07 |
| 3 | -0.5707 | -7.3061E-04 | 9.8795E-05 | -1.2673E-05 | 7.22E-07 |
| 6 | -10.8206 | 1.3263E-04 | 1.0177E-05 | -3.9071E-06 | 3.7497E-07 |
| 7 | -2.4361 | -4.1171E-04 | -3.7E-05 | 1.241E-05 | -9.5301E-07 |
| 12 | 1.2467 | -2.0233E-04 | 9.1801E-07 | -6.5682E-08 | 1.1294E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.0046 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.06 |  | 0.0072 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.58 to -0.54 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.17 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
