# Zoom viewfinder, angular magnification 0.5 to 1.26

- lens: US5956178A/embodiment-5
- source: US5956178A
- example: Embodiment 5, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.5 to 1.26 times as large as without
it. The patent's title is "Keplerian variable magnification viewfinder". Prisms are listed as plane
blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.504 | 27.5 | 11.15878 | 1.27227 | 14.30072 |
| 2 | 0.796 | not given | 6.1814 | 3.89338 | 16.657 |
| 3 | 1.259 | 10.1 | 2.3452 | 10.0798 | 14.30673 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.9013 | 1 | 1.58518 / 30.24 |  |
| 2 | 13.4056 | d2 | air | asphere |
| 3 | 8.7832 | 2.8 | 1.49108 / 57.57 | asphere |
| 4 | -8.4943 | d4 | air | asphere |
| 5 | -25.5385 | 1 | 1.58518 / 30.24 |  |
| 6 | 25.2715 | d6 | air |  |
| 7 | 12.5173 | 3 | 1.49108 / 57.57 | asphere |
| 8 | -35.895 | 6.978 | air |  |
| 9 | infinity | 1 | 1.52216 / 58.8 |  |
| 10 | infinity | 7.8 | air |  |
| 11 | infinity | 18.6 | 1.525 / 50.97 |  |
| 12 | infinity | 0.1 | air |  |
| 13 | 22.0718 | 4 | 1.49108 / 57.57 | asphere |
| 14 | -18.9403 | 0.5 | air |  |
| 15 | 8.2403 | 2.9 | 1.58518 / 30.24 |  |
| 16 | 6.8958 | 12 | air |  |
| 17 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6022 | 1.1798E-04 | -7.237E-05 | 8.5929E-06 | -3.5084E-07 | 0 | 0 | 0 |
| 3 | -3.1612 | 4.4967E-05 | -2.7184E-06 | -7.7524E-07 | -6.1964E-08 | -2.3853E-09 | 3.8816E-10 | -4.1806E-12 |
| 4 | -0.3833 | 6.4698E-06 | 3.6147E-05 | -4.4753E-06 | 1.0384E-07 | 0 | 0 | 0 |
| 7 | -3.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | -6.8607 | 8.8139E-06 | -4.3212E-07 | 1.7795E-09 | 1.1569E-11 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.504 |  | 0.002 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.259 |  | 0.005 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.06 | printed | printed with the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.796 |  | 0.0055 | printed | table of the zoom positions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.18 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
