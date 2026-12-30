# Zoom viewfinder, angular magnification 0.46 to 0.81

- lens: US5889620A/embodiment-4
- source: US5889620A
- example: Embodiment 4, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.46 to 0.81 times as large as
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

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.464 | 27.35 | 6.87908 | 1.13449 | 12.67853 |
| 2 | 0.624 | not given | 4.22846 | 2.4307 | 14.03294 |
| 3 | 0.815 | 14.5 | 2.08685 | 5.64693 | 12.95832 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.2693 | 1 | 1.58518 / 30.24 |  |
| 2 | 17.7496 | d2 | air | asphere |
| 3 | 7.9334 | 3.465 | 1.49108 / 57.57 | asphere |
| 4 | -7.2651 | d4 | air | asphere |
| 5 | 17.6678 | 1 | 1.58518 / 30.24 |  |
| 6 | 9.2991 | d6 | air |  |
| 7 | 10.4096 | 3 | 1.49108 / 57.57 | asphere |
| 8 | -21.486 | 1.1359 | air |  |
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
| 2 | -13.3843 | 2.7732E-05 | 1.7889E-05 | -2.9991E-06 | 1.8759E-07 | 0 | 0 | 0 |
| 3 | -6.8798 | 2.3514E-04 | 1.8689E-04 | -5.6446E-05 | 7.2011E-06 | -4.0422E-07 | -1.9716E-09 | 8.2776E-10 |
| 4 | 2.81 | 9.827E-04 | 1.5457E-04 | -1.6221E-05 | 1.105E-06 | 0 | 0 | 0 |
| 7 | -3.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | -4.3287 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.464 |  | 0.0019 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.815 |  | 0.0033 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.06 | printed | printed with the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.624 |  | 0.0055 | printed | table of the zoom positions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.25 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
