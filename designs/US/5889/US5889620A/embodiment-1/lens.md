# Zoom viewfinder, angular magnification 0.47 to 1.17

- lens: US5889620A/embodiment-1
- source: US5889620A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.47 to 1.17 times as large as
without it. The patent's title is "Finder optical system". Prisms are listed as plane blocks of
glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.467 | 27.4 | 12.30517 | 1.07581 |
| 2 | 0.739 | not given | 6.39377 | 4.81279 |
| 3 | 1.168 | 10.15 | 2.6549 | 10.72175 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.1834 | 1 | 1.58518 / 30.24 |  |
| 2 | 14.6781 | d2 | air | asphere |
| 3 | 9.318 | 3 | 1.49108 / 57.57 | asphere |
| 4 | -9.6218 | d4 | air | asphere |
| 5 | 440.1634 | 1 | 1.58518 / 30.24 |  |
| 6 | 13.3755 | 15.8 | air |  |
| 7 | 13.7046 | 3 | 1.49108 / 57.57 | asphere |
| 8 | -21.7772 | 7.2869 | air |  |
| 9 | infinity | 1 | 1.52216 / 58.8 |  |
| 10 | infinity | 8.39 | air |  |
| 11 | infinity | 15.24 | 1.5711 / 33.59 |  |
| 12 | infinity | 1 | air |  |
| 13 | 20.3196 | 3 | 1.49108 / 57.57 | asphere |
| 14 | -20.3618 | 15 | air |  |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.4242 | 3.0602E-05 | 8.033E-06 | -6.1918E-07 | 1.7469E-08 | 0 | 0 | 0 |
| 3 | -3.3034 | 4.6366E-05 | -2.2893E-06 | -5.3163E-07 | -3.6147E-09 | -2.8136E-10 | 8.4243E-11 | -7.0649E-13 |
| 4 | -0.762 | 1.1224E-04 | -6.3043E-06 | -1.6303E-07 | -4.6213E-09 | 0 | 0 | 0 |
| 7 | -3.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | -4.3287 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.467 |  | 0.0019 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.168 |  | 0.0047 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.06 | printed | printed with the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.739 |  | 0.0055 | printed | table of the zoom positions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.06 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
