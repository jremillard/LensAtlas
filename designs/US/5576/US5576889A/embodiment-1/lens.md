# Zoom viewfinder, angular magnification 0.28 to 0.52

- lens: US5576889A/embodiment-1
- source: US5576889A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5461
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.28 to 0.52 times as large as
without it. The patent's title is "Real-image zoom finder optical system". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), as the patent says, and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 11.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.6 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.283 | 37.45 | 14.77 | 0.38 |
| 2 | not given | not given | 9.75 | 2.84 |
| 3 | 0.531 | 20.19 | 6.09 | 6.21 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.38 | 1 | 1.58752 / 30.24 | asphere |
| 2 | 6.93 | d2 | air |  |
| 3 | 20 | 3.6 | 1.49329 / 57.64 |  |
| 4 | -7.11 | d4 | air | asphere |
| 5 | 15 | 16.05 | 1.58752 / 30.24 | asphere |
| 6 | infinity | 3 | air |  |
| 7 | 14 | 15.85 | 1.57177 / 34.49 |  |
| 8 | infinity | 4.79 | air |  |
| 9 | 24.78 | 2.5 | 1.49329 / 57.64 | asphere |
| 10 | -15.5 | 13 | air |  |
| 11 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.02 | 1.24E-04 | -7.61E-07 | 1.17E-09 | 0 |
| 4 | -0.9988 | -9.21E-05 | 4.06E-06 | 4.91E-09 | 0 |
| 5 | -16.5 | 4.07E-04 | -6.61E-06 | -1.35E-08 | -3.16E-10 |
| 9 | 0 | -1.25E-04 | 0 | -1E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.283 |  | 0.0073 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.531 |  | 0.014 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.01 to -1.00 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.04 dioptres of that.
- The patent prints ε = 1 + K for the conic constant. 1 is subtracted here.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The patent prints ε = 1 + K for the conic constant. 1 is subtracted here.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The table was read by a program and not by a person.
