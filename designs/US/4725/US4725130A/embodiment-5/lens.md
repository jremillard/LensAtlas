# Zoom viewfinder, angular magnification 0.342 to 0.632

- lens: US4725130A/embodiment-5
- source: US4725130A
- example: Embodiment 5, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.342 to 0.632 times as large as
without it. The patent's title is "Zoom finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.9 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d4 | d8 |
|---|---|---|---|---|
| 1 | 0.342 | 26.3 | 12.631 | 1.436 |
| 2 | 0.465 | not given | 8.406 | 7.176 |
| 3 | 0.632 | 15 | 5.297 | 14.975 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -426.641 | 1.7 | 1.585 | asphere |
| 2 | 14.846 | 4.05 | air |  |
| 3 | -28.022 | 1.7 | 1.491 |  |
| 4 | 51.547 | d4 | air |  |
| 5 | 858.599 | 3.65 | 1.6968 |  |
| 6 | -26.043 | 0.12 | air |  |
| 7 | 23.157 | 5 | 1.713 |  |
| 8 | -135.41 | d8 | air |  |
| 9 | -56.019 | 1.3 | 1.491 | asphere |
| 10 | 10.665 | 1.55 | air |  |
| 11 | -3138.185 | 1.3 | 1.491 |  |
| 12 | 38 | 11.8 | air | asphere |
| 13 | infinity | 1.8 | 1.491 |  |
| 14 | -23.618 | 12 | air |  |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -88767.508 | 2.050268E-06 | 0 |
| 9 | 14.640494 | -1.086817E-05 | 3.793458E-07 |
| 12 | -0.92 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.342 |  | 0.0014 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.465 |  | 0.0019 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.632 |  | 0.0025 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.06 | printed | printed with the table |
| f2 | focal length of surfaces 5 to 8 |  | 16 | mm | 0.064 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.04 dioptres of that.
- The table was read by a program and not by a person.
