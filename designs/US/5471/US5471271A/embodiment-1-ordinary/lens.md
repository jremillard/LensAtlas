# Zoom viewfinder, angular magnification 0.4 to 0.69

- lens: US5471271A/embodiment-1-ordinary
- source: US5471271A
- example: Embodiment 1, ordinary photography, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 0.69 times as large as without
it. The patent's title is "Real image mode variable magnification finder optical system". Prisms are
listed as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 13.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.1 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.4 | 25.6 | 6.3113 | 9.9194 | 1 |
| 2 | 0.53 | 19.65 | 4.6433 | 6.3172 | 6.2702 |
| 3 | 0.69 | 14.95 | 4.1973 | 1.5016 | 11.5319 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.3825 | 1.5 | 1.58423 / 30.49 |  |
| 2 | 15.7132 | d2 | air | asphere |
| 3 | 4.853 | 2.679 | 1.49241 / 57.66 | asphere |
| 4 | 6.9773 | d4 | air |  |
| 5 | 35.3666 | 3 | 1.49241 / 57.66 |  |
| 6 | -12.8808 | d6 | air | asphere |
| 7 | 14.5848 | 21 | 1.49241 / 57.66 |  |
| 8 | infinity | 1 | air |  |
| 9 | infinity | 23.5 | 1.49241 / 57.66 |  |
| 10 | infinity | 2.8 | air |  |
| 11 | 22.0089 | 3.207 | 1.49241 / 57.66 |  |
| 12 | -18.5397 | 20 | air | asphere |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.116E-03 | -6.008E-06 | 1.043E-06 |
| 3 | 0 | -1.5731E-03 | 9.2218E-06 | -2.1136E-06 |
| 6 | 0 | 1.2234E-04 | -1.825E-06 | 4.5131E-08 |
| 12 | 0 | 7.4822E-05 | -5.0612E-07 | 5.4551E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.53 |  | 0.0056 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.69 |  | 0.0055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.47 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.17 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The table was read by a program and not by a person.
