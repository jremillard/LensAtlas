# Zoom viewfinder with an upright image, 0.48 to 1.36

- lens: US5191477A/embodiment-11
- source: US5191477A
- example: Eleventh embodiment, tables 21 and 22 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha: the eye looks through it. The patent's title is
"Zoom finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye. Its
  distance is not printed; 15 mm is used.

| position | d2 | d6 |
|---|---|---|
| 1 | 32.44 | 17.41 |
| 2 | 6.2 | 40.87 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.688 | 1.8 | 1.49176 / 57.4 | asphere |
| 2 | 25.92 | d2 | air |  |
| 3 | 18.228 | 5 | 1.49176 / 57.4 | asphere |
| 4 | -10.154 | 0.2 | air |  |
| 5 | -10.788 | 2 | 1.80518 / 25.4 |  |
| 6 | -18.093 | d6 | air |  |
| 7 | 23.988 | 3 | 1.49176 / 57.4 | asphere |
| 8 | 28.516 | 12.57 | air |  |
| 9 | 17.416 | 40.63 | 1.49176 / 57.4 |  |
| 10 | infinity | 2.5 | air |  |
| 11 | 12.751 | 5.4 | 1.49176 / 57.4 | asphere |
| 12 | 73.33 | 15 | air | asphere |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -7.49 | 0 | -6.75E-07 | 6.1E-09 |
| 3 | -1.81 | -3.73E-05 | 6.24E-07 | -3.135E-08 |
| 7 | -6.9 | 0 | 1.13E-08 | 0 |
| 11 | 0.7639 | 2.428E-05 | -5.92E-07 | 1.334E-08 |
| 12 | 0 | 1.94E-04 | -1.125E-06 | 5.95E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_change | largest change of the convergence between the positions | at the pupil of the eye | 0 | 1/m | 0.12 | printed | "to keep a constant diopter" in the text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.97 to -0.91 dioptres (1/m; negative: as from an object
  in front of the eye) at the 2 positions. One wrong radius would change that by much more, so it
  checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.02 dioptres of that.
- The patent prints no magnifications. It only says that the zoom keeps the dioptres constant.
- The same tables are printed in US5309286A, a later patent of the same family.
- The radius of surface 7 is printed as 23.988 here and as 23.998 in US5309286A. The difference is
  without effect.
- The table was read by an AI from the text of the patent and traced before it was taken.
