# Zoom viewfinder, angular magnification 0.42 to 0.77

- lens: US5173806A/embodiment-5
- source: US5173806A
- example: Embodiment 5, in text.md
- type: viewfinder
- elements: 7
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

| position | angular magnification | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.41 | 25.8 | 7.958 | 6.772 | 4 |
| 2 | not given | not given | 4.466 | 2.65 | 11.606 |
| 3 | 0.77 | 13.2 | 1 | 3 | 14.719 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.8327 | 1 | 1.58362 / 30.37 | asphere |
| 2 | 37.5031 | d2 | air |  |
| 3 | 8.497 | 3.2732 | 1.4926 / 58.02 | asphere |
| 4 | -8.833 | 0.2 | air |  |
| 5 | -120.6533 | 1 | 1.4926 / 58.02 |  |
| 6 | 103.0671 | d6 | air |  |
| 7 | -10.514 | 1 | 1.58362 / 30.37 |  |
| 8 | -13.9068 | d8 | air | asphere |
| 9 | 10.6502 | 2.8 | 1.4926 / 58.02 |  |
| 10 | infinity | 1 | air |  |
| 11 | 31.633 | 34.64 | 1.4926 / 58.02 |  |
| 12 | infinity | 0.41 | air |  |
| 13 | 19.0038 | 2.5 | 1.4926 / 58.02 |  |
| 14 | -31.8279 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 9.7742E-05 | -1.9367E-05 | 8.6329E-07 |
| 3 | 0 | -6.9052E-04 | 7.2214E-06 | -9.4792E-07 |
| 8 | 0 | 8.6671E-05 | 1.8992E-05 | -5.9108E-07 |
| 14 | 0 | 5.9684E-05 | -1.6497E-06 | 3.6267E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.41 |  | 0.0067 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.77 |  | 0.0055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.52 to -0.50 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.03 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- The table was read by a program and not by a person.
