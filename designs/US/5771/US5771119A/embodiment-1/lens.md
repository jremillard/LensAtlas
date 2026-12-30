# Zoom viewfinder, angular magnification 0.36 to 1.09

- lens: US5771119A/embodiment-1
- source: US5771119A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.36 to 1.09 times as large as
without it. The patent's title is "Real-image variable magnification viewfinder". Prisms are listed
as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.3 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.36 | 24.65 | 2.575 | 17.436 | 4.75 |
| 2 | not given | 14 | 7.476 | 10.047 | 7.237 |
| 3 | 1.09 | 8.35 | 6.254 | 2.866 | 15.635 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.49176 / 57.4 |  |
| 2 | -16.95 | d2 | air | asphere |
| 3 | -12.78 | 1 | 1.49176 / 57.4 |  |
| 4 | 9.33 | d4 | air | asphere |
| 5 | 12.18 | 3.24 | 1.49176 / 57.4 | asphere |
| 6 | -12.04 | d6 | air |  |
| 7 | infinity | 11 | air |  |
| 8 | 12.93 | 4.5 | 1.49176 / 57.4 |  |
| 9 | infinity | 4.8 | air |  |
| 10 | infinity | 25.4 | 1.49176 / 57.4 |  |
| 11 | infinity | 2.48 | air |  |
| 12 | 24.27 | 2.7 | 1.49176 / 57.4 | asphere |
| 13 | -24.44 | 17 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 1.449415553 | 1.600382072755E-04 | 0 |
| 4 | -5.149814004 | 0 | 0 |
| 5 | -7.739281205 | 9.930074927172E-05 | -1.734781045049E-06 |
| 12 | -6.417304855 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.36 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.09 |  | 0.0055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of 0.00 to 0.01 dioptres (1/m; negative: as from an object in
  front of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.07 dioptres of that.
- The table was read by a program and not by a person.
