# Zoom viewfinder, angular magnification 0.42 to 0.77

- lens: US5173806A/embodiment-3
- source: US5173806A
- example: Embodiment 3, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.42 to 0.77 times as large as
without it. The patent's title is "Keplerian variable magnification viewfinder". Prisms are listed
as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.3 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.41 | 25.6 | 8.379 | 5.52 | 1 |
| 2 | not given | not given | 5.292 | 2.684 | 6.92 |
| 3 | 0.77 | 13.3 | 1 | 1 | 12.89 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.4527 | 1 | 1.58362 / 30.37 |  |
| 2 | 110.4223 | d2 | air |  |
| 3 | 7.6585 | 6.9033 | 1.4926 / 58.02 |  |
| 4 | -8.7306 | d4 | air | asphere |
| 5 | -9.1882 | 1 | 1.58362 / 30.37 |  |
| 6 | -44.4065 | d6 | air | asphere |
| 7 | 12.7696 | 2.7 | 1.4926 / 58.02 |  |
| 8 | infinity | 1 | air |  |
| 9 | 31.633 | 34.64 | 1.4926 / 58.02 |  |
| 10 | infinity | 0.41 | air |  |
| 11 | 19.0038 | 2.5 | 1.4926 / 58.02 |  |
| 12 | -31.8279 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 7.9247E-04 | 1.0034E-05 | 2.1957E-07 |
| 6 | 0 | -7.9807E-05 | -1.2716E-05 | 4.3315E-07 |
| 12 | 0 | 5.9684E-05 | -1.6497E-06 | 3.6267E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.41 |  | 0.0066 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.77 |  | 0.0055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.51 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.07 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- The table was read by a program and not by a person.
