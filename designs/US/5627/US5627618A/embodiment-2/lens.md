# Zoom viewfinder, angular magnification 0.395 to 1.312

- lens: US5627618A/embodiment-2
- source: US5627618A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.27 to 8.09
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom viewfinder by Minolta Camera Kabushiki Kaisha: the eye looks through it and sees the scene
0.395 to 1.312 times as large as without it. The patent's title is "Compact high-zoom-ratio
real-image finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 5.2 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.395 | 25.27 | 0.5 | 6.8 | 5.1 |
| 2 | 0.72 | not given | 5.638 | 2.911 | 3.851 |
| 3 | 1.312 | 8.09 | 9.104 | 2.865 | 0.432 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.864 | 2.4 | 1.49329 / 57.64 | element 1 |
| 2 | -36.444 | d2 | air | asphere |
| 3 | -33.986 | 1 | 1.49329 / 57.64 | element 2 |
| 4 | 6.512 | d4 | air | asphere |
| 5 | -5.583 | 1 | 1.58752 / 30.24 | element 3 |
| 6 | -17.289 | d6 | air |  |
| 7 | 8.527 | 3.4 | 1.49329 / 57.64 | element 4, asphere |
| 8 | -6.1 | 1.785 | air | asphere |
| 9 | infinity | 15.5 | 1.5785 / 33.99 | prism |
| 10 | infinity | 1.5 | air |  |
| 11 | 22.5 | 26.126 | 1.58752 / 30.24 | prism |
| 12 | infinity | 0.5 | air |  |
| 13 | 21.005 | 2 | 1.49329 / 57.64 | element 5 |
| 14 | -15.01 | 0 | air | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -20.088 |
| 4 | -0.96 |
| 7 | -5.215 |
| 8 | -1.069 |
| 14 | -3 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.395 |  | 0.0079 | printed | Embodiment 2 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.72 |  | 0.0144 | printed | Embodiment 2 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.312 |  | 0.0262 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with -1.0, -1.0, -1.0 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by an AI from the text of the patent and traced before it was taken.
