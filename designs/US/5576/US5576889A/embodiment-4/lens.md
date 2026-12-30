# Zoom viewfinder, angular magnification 0.28 to 0.62

- lens: US5576889A/embodiment-4
- source: US5576889A
- example: Embodiment 4, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5461
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.28 to 0.62 times as large as
without it. The patent's title is "Real-image zoom finder optical system". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), as the patent says, and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.9 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.282 | 8.1 | 2.5 |
| 2 | not given | 4.03 | 5.22 |
| 3 | 0.634 | 1.32 | 9.29 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50 | 1 | 1.58752 / 30.24 | asphere |
| 2 | 7.71 | d2 | air |  |
| 3 | 11 | 2 | 1.49329 / 57.64 | asphere |
| 4 | -5.94 | d4 | air | asphere |
| 5 | 9 | 10 | 1.49329 / 57.64 | asphere |
| 6 | infinity | 3 | air |  |
| 7 | 14 | 15.85 | 1.57177 / 34.49 |  |
| 8 | infinity | 4.79 | air |  |
| 9 | 24.78 | 2.5 | 1.49329 / 57.64 | asphere |
| 10 | -15.5 | 13 | air |  |
| 11 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 177 | -1.34E-04 | 9.21E-05 | -6.617E-05 | 0 |
| 3 | -35.3 | -1.88E-03 | 4.22E-04 | -8.05E-05 | 0 |
| 4 | 2.32 | -2.52E-03 | 4.32E-04 | -4.85E-05 | -3.16E-10 |
| 5 | -0.869 | -1.08E-03 | 1.42E-04 | -1.21E-05 | 4.35E-07 |
| 9 | 1 | -1.25E-04 | 0 | -1E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.282 |  | 0.0065 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.634 |  | 0.015 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.97 to -0.85 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.08 dioptres of that.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- The table was read by a program and not by a person.
