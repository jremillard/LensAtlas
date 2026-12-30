# Zoom viewfinder, angular magnification 0.32 to 0.97

- lens: US5771119A/embodiment-2
- source: US5771119A
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.32 to 0.97 times as large as
without it. The patent's title is "Real-image variable magnification viewfinder". Prisms are listed
as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.9 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.32 | 24.65 | 1.8 | 18.417 | 4.75 |
| 2 | not given | 14.5 | 6.524 | 11.299 | 7.149 |
| 3 | 0.97 | 8.35 | 5.724 | 4.087 | 15.221 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.49176 / 57.4 |  |
| 2 | -16.129 | d2 | air | asphere |
| 3 | -12.285 | 1 | 1.49176 / 57.4 |  |
| 4 | 8.714 | d4 | air | asphere |
| 5 | 12.439 | 3.03 | 1.49176 / 57.4 | asphere |
| 6 | -11.753 | d6 | air |  |
| 7 | infinity | 11 | air |  |
| 8 | 11.1 | 4.5 | 1.49176 / 57.4 |  |
| 9 | infinity | 4.8 | air |  |
| 10 | infinity | 25.4 | 1.49176 / 57.4 |  |
| 11 | infinity | 2.55 | air |  |
| 12 | 26.842 | 3 | 1.49176 / 57.4 | asphere |
| 13 | -22.671 | 17 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 1.18718634036 | 1.771692856939E-04 | 0 |
| 4 | -5.376611095 | 0 | 0 |
| 5 | -8.348755689 | 1.214176906207E-04 | -2.638566830767E-06 |
| 12 | -11.19761956 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.32 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.97 |  | 0.0057 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.05 to 0.06 dioptres (1/m; negative: as from an object in
  front of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.08 dioptres of that.
- A4 of surface 2 is printed as 0.1771692856939E-1. No ray at the edge of the field comes together
  with that; with E-3, as in embodiments 1 and 3, they do. E-3 is taken.
- The table was read by a program and not by a person.
