# Zoom viewfinder, angular magnification 0.31 to 0.87

- lens: US5717521A/embodiment-2
- source: US5717521A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 35.6 to 11.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Samsung Aerospace Industries, Ltd.: the eye looks through it and sees the scene
0.31 to 0.87 times as large as without it. The patent's title is "Super wide-angle variable
magnification view finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.5 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 0.31 | 35.6 | 2.743 | 12.012 | 8.76 |
| 2 | 0.672 | 15.9 | 4.165 | 2.108 | 17.235 |
| 3 | 0.87 | 11.95 | 1.352 | 1.2 | 20.973 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.932 | 1 | 1.492 / 57.4 | element 1 |
| 2 | 13.731 | d2 | air | asphere |
| 3 | 8.079 | 1.29 | 1.492 / 57.4 | element 2, asphere |
| 4 | 5.018 | d4 | air | asphere |
| 5 | 8.238 | 3.2 | 1.492 / 57.4 | element 3, asphere |
| 6 | -7.066 | 0.1 | air |  |
| 7 | -25.441 | 1 | 1.84666 / 23.8 | element 4 |
| 8 | 25.441 | 1.65 | 1.48749 / 70.4 | element 5 |
| 9 | -30.53 | d9 | air |  |
| 10 | 17.57 | 2.2 | 1.492 / 57.4 | element 6, asphere |
| 11 | -24.595 | 4.15 | air |  |
| 12 | infinity | 30.7 | 1.5168 / 64.2 | element 7 |
| 13 | infinity | 0.7 | air |  |
| 14 | 30.292 | 4.47 | 1.67003 / 47.2 | element 8 |
| 15 | -8.184 | 1 | 1.74077 / 27.8 | element 9 |
| 16 | -24.237 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 4.080533 | -6.149298E-05 | -2.988882E-05 | 0 | 0 |
| 3 | -33.88649 | 2.999007E-03 | -5.078958E-04 | 2.299126E-05 | -5.372258E-07 |
| 4 | -14.07004 | 5.212587E-03 | -7.360252E-04 | 3.854404E-05 | -8.04487E-07 |
| 5 | -18.995 | 1.974032E-03 | -1.631894E-04 | 5.823079E-06 | -5.372258E-07 |
| 10 | -150 | 9.91881E-04 | -5.604448E-05 | 1.536202E-06 | -1.828773E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 19 mm behind the last surface | 0.31 |  | 0.0062 | printed | Embodiment 2 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 19 mm behind the last surface | 0.87 |  | 0.0174 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the glasses 1.56883 / 56.0 and 1.72825 / 28.2 for the eyepiece. With them the
  light leaves with -13.5 dioptres and the magnifications are 22 percent too small. US5917650A by
  the same maker has the same eyepiece (radii 30.292, -8.184, -24.237) with 1.67003 / 47.2 and
  1.74077 / 27.8; with these the light leaves parallel at all positions and the printed
  magnifications come out, so they are used.
- The last thickness of the table, 19 mm, is taken as the distance to the pupil of the eye.
- The table prints the same A10 for surfaces 3 and 5; one of them may be a copy. At the edge of the
  wide-angle field the pencils are less sharp than in the first embodiment.
- The light leaves with 0.0, 0.0, 0.0 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
