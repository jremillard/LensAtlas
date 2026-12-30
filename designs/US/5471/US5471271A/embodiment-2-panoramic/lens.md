# Zoom viewfinder, angular magnification 0.48 to 0.83

- lens: US5471271A/embodiment-2-panoramic
- source: US5471271A
- example: Embodiment 2, panoramic photography, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.48 to 0.83 times as large as
without it. The patent's title is "Real image mode variable magnification finder optical system".
Prisms are listed as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 13.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.5 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.48 | 23.2 | 2.606 | 9.3167 | 2.8074 |
| 2 | 0.64 | 17.5 | 1.4086 | 5.9585 | 7.363 |
| 3 | 0.83 | 13.2 | 1.1928 | 1.4632 | 12.074 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.8006 | 2.49 | 1.58423 / 30.49 |  |
| 2 | 8.8501 | d2 | air | asphere |
| 3 | 8.9154 | 1.5 | 1.49241 / 57.66 | asphere |
| 4 | 42.5815 | d4 | air |  |
| 5 | 21.1462 | 3.302 | 1.49241 / 57.66 |  |
| 6 | -13.3652 | d6 | air | asphere |
| 7 | 18.4488 | 21 | 1.49241 / 57.66 |  |
| 8 | infinity | 1 | air |  |
| 9 | infinity | 23.5 | 1.49241 / 57.66 |  |
| 10 | infinity | 2.803 | air |  |
| 11 | 22.9085 | 3.148 | 1.49241 / 57.66 |  |
| 12 | -17.9799 | 20 | air | asphere |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -4.0905E-04 | -3.0308E-05 | 1.5734E-06 |
| 3 | 0 | -4.2947E-04 | -6.4986E-07 | -1.9813E-07 |
| 6 | 0 | 1.4218E-04 | -5.6906E-07 | 2.1351E-08 |
| 12 | 0 | 7.6433E-05 | -5.436E-07 | 5.7532E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.48 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.64 |  | 0.0099 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.83 |  | 0.0055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.49 to -0.45 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.06 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The table was read by a program and not by a person.
