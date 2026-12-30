# Zoom viewfinder, angular magnification 0.406 to 0.749

- lens: US4725130A/embodiment-2
- source: US4725130A
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.406 to 0.749 times as large as
without it. The patent's title is "Zoom finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.2 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d4 | d8 |
|---|---|---|---|---|
| 1 | 0.406 | 26.3 | 20.204 | 1.41 |
| 2 | 0.551 | not given | 14.464 | 5.634 |
| 3 | 0.749 | 15 | 10.24 | 11.374 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -191.722 | 1.7 | 1.491 |  |
| 2 | 10.81 | 2.6 | air | asphere |
| 3 | -49.842 | 1.7 | 1.491 |  |
| 4 | 29.785 | d4 | air | asphere |
| 5 | 53.052 | 3.75 | 1.491 | asphere |
| 6 | -21.082 | 0.15 | air |  |
| 7 | 16.872 | 3.95 | 1.491 |  |
| 8 | -180.215 | d8 | air | asphere |
| 9 | -31.998 | 1.5 | 1.491 | asphere |
| 10 | 16.787 | 12 | air |  |
| 11 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -0.196027 | -2.219476E-05 |
| 4 | -0.624045 | -6.02606E-06 |
| 5 | -7.229509 | -3.151942E-06 |
| 8 | -56.14343 | 2.31673E-06 |
| 9 | -2.612429 | 9.197489E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.406 |  | 0.0016 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.551 |  | 0.0022 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.749 |  | 0.003 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.06 | printed | printed with the table |
| f2 | focal length of surfaces 5 to 8 |  | 16 | mm | 0.064 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 to -0.99 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.09 dioptres of that.
- The table was read by a program and not by a person.
