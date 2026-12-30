# Zoom viewfinder, angular magnification 0.30 to 0.69

- lens: US5576889A/embodiment-2
- source: US5576889A
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 33.29 to 3.6
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.30 to 0.69 times as large as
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
| 1 | 0.304 | 33.29 | 13.72 | 1 |
| 2 | not given | not given | 8.08 | 4.74 |
| 3 | 0.685 | 14.58 | 4.35 | 10.34 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.2 | 1 | 1.58752 / 30.24 | asphere |
| 2 | 5.77 | d2 | air | asphere |
| 3 | 14.26 | 3.6 | 1.49329 / 57.64 |  |
| 4 | -8.28 | d4 | air | asphere |
| 5 | 15 | 16.05 | 1.58752 / 30.24 | asphere |
| 6 | infinity | 3 | air |  |
| 7 | 16 | 15.85 | 1.57177 / 34.49 |  |
| 8 | infinity | 4.85 | air |  |
| 9 | 24.78 | 2.5 | 1.49329 / 57.64 | asphere |
| 10 | -15.5 | 13 | air |  |
| 11 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 12.3 | 7.560E-05 | -1.770E-05 | 7.500E-08 | 0 |
| 2 | -0.099 | -2.470E-04 | 1.540E-06 | -3.220E-06 | 3.000E-08 |
| 4 | -1.139 | -6.780E-05 | 2.920E-06 | 1.060E-07 | 0 |
| 5 | -20 | 3.650E-04 | -9.540E-06 | -5.330E-07 | 3.960E-08 |
| 9 | 0 | -1.250E-04 | 0 | -2.400E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.304 |  | 0.0079 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.685 |  | 0.018 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.01 to -0.98 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- The patent prints ε = 1 + K for the conic constant. 1 is subtracted here.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The table was read by an AI from the text of the patent and traced before it was taken.
