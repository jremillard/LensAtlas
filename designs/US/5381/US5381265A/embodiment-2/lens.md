# Zoom viewfinder, angular magnification 0.42 to 0.66

- lens: US5381265A/embodiment-2
- source: US5381265A
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.42 to 0.66 times as large as
without it. The patent's title is "Keplerian zoom finder optical system". Prisms are listed as plane
blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.4195 | 26.2 | 6.3925 | 10.6011 |
| 2 | 0.5266 | not given | 3.34 | 13.0065 |
| 3 | 0.6636 | 15.6 | 0.8696 | 16.0853 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.6777 | 1.2 | 1.5741 / 35.09 |  |
| 2 | 33.8468 | d2 | air |  |
| 3 | 13.6162 | 3.6 | 1.49108 / 57.57 | asphere |
| 4 | -9.3462 | d4 | air |  |
| 5 | 16.2139 | 3.6 | 1.49108 / 57.57 | asphere |
| 6 | -15.9508 | 4.3915 | air |  |
| 7 | infinity | 0.7 | 1.52216 / 58.8 |  |
| 8 | infinity | 4.5 | air |  |
| 9 | infinity | 26 | 1.49108 / 57.57 |  |
| 10 | -25.4 | 1 | air |  |
| 11 | 23.8 | 2.4 | 1.49108 / 57.57 |  |
| 12 | -147.8 | 15 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 3 | -10.515 | 9.9973E-07 | -7.7249E-08 |
| 5 | -11.878 | 3.1355E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4195 |  | 0.0017 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.5266 |  | 0.0021 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.6636 |  | 0.0027 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -0.7 | 1/m | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.70 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.03 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
