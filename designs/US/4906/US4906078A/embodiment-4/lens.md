# Zoom viewfinder, angular magnification 0.46 to 1.17

- lens: US4906078A/embodiment-4
- source: US4906078A
- example: Embodiment 4, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.46 to 1.17 times as large as
without it. The patent's title is "Variable magnification viewfinder". Prisms are listed as plane
blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.5 mm for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d2 | d8 | d10 |
|---|---|---|---|
| 1 | 21.922 | 13.211 | 12.356 |
| 2 | 15.395 | 31.439 | 0.656 |
| 3 | 4.992 | 39.497 | 3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -69.42 | 1.56 | 1.49216 / 57.5 |  |
| 2 | 15.693 | d2 | air |  |
| 3 | 22.782 | 2 | 1.72916 / 54.68 |  |
| 4 | -35.678 | 1.21 | air |  |
| 5 | -11.979 | 1.34 | 1.80518 / 25.43 |  |
| 6 | -50.276 | 1 | air |  |
| 7 | -434.06 | 2.9 | 1.49216 / 57.5 |  |
| 8 | -9.795 | d8 | air | asphere |
| 9 | -108.802 | 2.5 | 1.49216 / 57.5 |  |
| 10 | -21.628 | d10 | air | asphere |
| 11 | 22.627 | 43.4 | 1.49216 / 57.5 |  |
| 12 | -22.627 | 0.2 | air |  |
| 13 | 9.977 | 2.76 | 1.49216 / 57.5 | asphere |
| 14 | 12.332 | 16.3 | air |  |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.1634E-04 | 0 | 0 | 0 |
| 10 | 0 | -1.7234E-05 | 3.0064E-06 | -6.4352E-08 | 9.0312E-10 |
| 13 | 0 | -4.4249E-05 | -3.6906E-07 | -6.5538E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fii | focal length of surfaces 11 to 14 |  | 27.28 | mm | 0.11 | printed | printed with the table |
| fi_1 | focal length of surfaces 1 to 10 | position 1 | 12.549 | mm | 0.05 | printed | printed with the table |
| fi_3 | focal length of surfaces 1 to 10 | position 3 | 32 | mm | 0.12 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.51 to -0.50 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.22 dioptres of that.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- The table was read by a program and not by a person.
