# Viewfinder, angular magnification 0.45

- lens: US5880881A/embodiment-1
- source: US5880881A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder: the eye looks through it and sees the scene 0.45 times as large as without it. The
patent's title is "Real image mode finder optical system". Prisms are listed as plane blocks of
glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.4 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.459 | 5 | 1.49241 / 57.66 |  |
| 2 | -6.602 | 0.9 | air | asphere |
| 3 | infinity | 9.5 | 1.49241 / 57.66 |  |
| 4 | infinity | 1 | air |  |
| 5 | 35 | 27 | 1.49241 / 57.66 |  |
| 6 | -25.861 | 0.4 | air |  |
| 7 | 23.054 | 2.8 | 1.49241 / 57.66 | asphere |
| 8 | -43.737 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.141 | 1.0728E-03 | 3.2536E-06 | 1.8439E-07 |
| 7 | 0.8 | -3.9571E-05 | 5.0131E-07 | -1.3115E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.45 |  | 0.0055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.04 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
