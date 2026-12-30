# Zoom viewfinder, angular magnification 0.34 to 0.6

- lens: US5550674A/table-1
- source: US5550674A
- example: Table 1, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.34 to 0.6 times as large as without
it. The patent's title is "Real time type viewfinder". Prisms are listed as plane blocks of glass,
so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.8 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d6 |
|---|---|---|---|
| 1 | 0.34 | 15.46 | 11.26 |
| 2 | 0.59 | 8.47 | 17.65 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.146 | 1.5 | 1.49176 / 57.4 | asphere |
| 2 | 6.944 | d2 | air | asphere |
| 3 | 10.139 | 2.8 | 1.49176 / 57.4 | asphere |
| 4 | -8.19 | 0.2 | air |  |
| 5 | -13.636 | 1.5 | 1.58547 / 29.9 |  |
| 6 | -23.026 | d6 | air | asphere |
| 7 | -86.734 | 2 | 1.49176 / 57.4 | asphere |
| 8 | -93.622 | 2.88 | air | asphere |
| 9 | 11.05 | 3.5 | 1.49176 / 57.4 |  |
| 10 | infinity | 4 | air |  |
| 11 | infinity | 21.7 | 1.49176 / 57.4 |  |
| 12 | infinity | 1.2 | air |  |
| 13 | 19.77 | 2.6 | 1.49176 / 57.4 | asphere |
| 14 | -14.63 | 1.2 | air |  |
| 15 | -14.63 | 1.2 | 1.49176 / 57.4 |  |
| 16 | -21.312 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -3.706E-04 | 2.057E-05 | -2.616E-07 |
| 2 | 0 | -1.059E-03 | 2.803E-05 | 0 |
| 3 | 0 | -5.554E-04 | -5.784E-06 | -1.831E-07 |
| 6 | 0 | 0 | -2.327E-06 | -3.121E-07 |
| 7 | 0 | -3.83E-03 | 2.748E-05 | 0 |
| 8 | 0 | -4.395E-03 | 1.321E-04 | -2.115E-06 |
| 13 | 0 | -9.429E-05 | 3.1E-07 | -5.852E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.34 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.59 |  | 0.0068 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface, every position | -1 | 1/m | 0.14 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.96 to -0.88 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.02 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
