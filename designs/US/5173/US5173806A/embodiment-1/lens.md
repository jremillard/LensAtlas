# Zoom viewfinder, angular magnification 0.41 to 0.77

- lens: US5173806A/embodiment-1
- source: US5173806A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.41 to 0.77 times as large as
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
| 1 | 0.41 | 25.8 | 9.116 | 5.667 | 5.094 |
| 2 | not given | not given | 5.29 | 2.175 | 12.413 |
| 3 | 0.76 | 13.2 | 1 | 1 | 17.868 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.4443 | 1 | 1.58362 / 30.37 | asphere |
| 2 | 128.2557 | d2 | air |  |
| 3 | 7.656 | 5.223 | 1.4926 / 58.02 |  |
| 4 | -13.7998 | d4 | air | asphere |
| 5 | -36.5906 | 1 | 1.58362 / 30.37 |  |
| 6 | 71.2092 | d6 | air | asphere |
| 7 | 13.6359 | 2.9 | 1.4926 / 58.02 |  |
| 8 | infinity | 1 | air |  |
| 9 | 30.7824 | 39.9 | 1.4926 / 58.02 |  |
| 10 | infinity | 0.82 | air |  |
| 11 | 20.352 | 2.5 | 1.4926 / 58.02 |  |
| 12 | -43.4091 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.0788E-05 | -4.0427E-05 | 6.2311E-06 |
| 4 | 0 | 6.5521E-04 | 5.8398E-06 | 1.053E-07 |
| 6 | 0 | 8.6696E-06 | -1.9119E-07 | 3.5113E-07 |
| 12 | 0 | 4.3888E-05 | -1.5059E-06 | 3.3661E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.41 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.76 |  | 0.0081 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.51 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.02 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- The table was read by a program and not by a person.
