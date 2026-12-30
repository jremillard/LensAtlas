# Zoom viewfinder, angular magnification 0.39 to 0.719

- lens: US4725130A/embodiment-6
- source: US4725130A
- example: Embodiment 6, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.39 to 0.719 times as large as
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.2 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d4 | d8 |
|---|---|---|---|---|
| 1 | 0.39 | 26.3 | 14.167 | 1.387 |
| 2 | 0.529 | not given | 8.786 | 5.348 |
| 3 | 0.719 | 15 | 4.826 | 10.729 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.937 | 1.7 | 1.585 | asphere |
| 2 | 16.254 | 4.65 | air |  |
| 3 | -35.488 | 1.7 | 1.491 |  |
| 4 | 38.052 | d4 | air |  |
| 5 | 197.339 | 3.95 | 1.713 |  |
| 6 | -26.916 | 0.12 | air |  |
| 7 | 19.955 | 5.35 | 1.713 |  |
| 8 | -378.114 | d8 | air |  |
| 9 | -42.573 | 1.3 | 1.491 | asphere |
| 10 | 12.621 | 1.6 | air |  |
| 11 | -34.882 | 1.3 | 1.491 |  |
| 12 | 37.44 | 11.8 | air | asphere |
| 13 | infinity | 1.8 | 1.491 |  |
| 14 | -24.126 | 12 | air |  |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 137.0039 | 9.793942E-07 | 0 |
| 9 | -0.724112 | 7.45083E-07 | -1.623024E-07 |
| 12 | -1.12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.39 |  | 0.0016 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.529 |  | 0.0021 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.719 |  | 0.0029 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.06 | printed | printed with the table |
| f2 | focal length of surfaces 5 to 8 |  | 15 | mm | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.01 dioptres of that.
- The table was read by a program and not by a person.
