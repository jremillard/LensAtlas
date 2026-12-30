# Zoom viewfinder, angular magnification 0.435 to 0.653

- lens: US4725130A/embodiment-1
- source: US4725130A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.435 to 0.653 times as large as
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d4 | d8 |
|---|---|---|---|---|
| 1 | 0.435 | 24.25 | 14.569 | 1.462 |
| 2 | 0.533 | not given | 11.647 | 3.848 |
| 3 | 0.653 | 16.7 | 9.262 | 6.769 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -174.149 | 1.7 | 1.491 | asphere |
| 2 | 10.354 | 2.13 | air |  |
| 3 | -42.278 | 1.7 | 1.585 |  |
| 4 | 21.733 | d4 | air | asphere |
| 5 | 68.861 | 3.4 | 1.491 | asphere |
| 6 | -16.287 | 0.15 | air |  |
| 7 | 14.988 | 3.5 | 1.58913 |  |
| 8 | -284.196 | d8 | air |  |
| 9 | -36.321 | 1.5 | 1.491 | asphere |
| 10 | 12.366 | 13 | air |  |
| 11 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | -7348.7288 | -1.681488E-05 |
| 4 | -0.59832 | 6.331871E-06 |
| 5 | -27.731714 | -3.143541E-06 |
| 9 | -1.257888 | 5.770896E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.435 |  | 0.0017 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.533 |  | 0.0021 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.653 |  | 0.0026 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1.04 | 1/m | 0.06 | printed | printed with the table |
| f2 | focal length of surfaces 5 to 8 |  | 13 | mm | 0.052 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.04 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.12 dioptres of that.
- The table was read by a program and not by a person.
