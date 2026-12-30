# Zoom viewfinder with an upright image, 0.48 to 1.35

- lens: US5191477A/embodiment-13
- source: US5191477A
- example: Thirteenth embodiment, tables 25 and 26 in text.md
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
| 1 | 33.36 | 8.21 |
| 2 | 6.93 | 30.76 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.904 | 1.8 | 1.49176 / 57.4 | asphere |
| 2 | 29.019 | d2 | air |  |
| 3 | 18.796 | 5 | 1.49176 / 57.4 | asphere |
| 4 | -9.803 | 0.2 | air |  |
| 5 | -10.331 | 2 | 1.80518 / 25.4 |  |
| 6 | -17.05 | d6 | air |  |
| 7 | 9.971 | 3 | 1.49176 / 57.4 |  |
| 8 | 8.379 | 19.62 | air |  |
| 9 | 16.599 | 3 | 1.49176 / 57.4 |  |
| 10 | infinity | 28.64 | air |  |
| 11 | 12.765 | 5.4 | 1.49176 / 57.4 | asphere |
| 12 | 78.585 | 15 | air | asphere |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -8.5809377 | 0 | -5.9454011E-07 | 5.832328E-09 |
| 3 | -1.9156488 | -5.4162735E-05 | 7.2361394E-07 | -3.6248437E-08 |
| 11 | 0.011731406 | 8.9486651E-06 | -3.3933025E-07 | -9.0273365E-09 |
| 12 | 0 | 1.287335E-04 | -1.4377288E-06 | 3.5499975E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_change | largest change of the convergence between the positions | at the pupil of the eye | 0 | 1/m | 0.12 | printed | "to keep a constant diopter" in the text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.03 dioptres (1/m; negative: as from an object in front
  of the eye) at the 2 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.05 dioptres of that.
- The patent prints no magnifications. It only says that the zoom keeps the dioptres constant.
- The same tables are printed in US5309286A, a later patent of the same family.
- The table was read by an AI from the text of the patent and traced before it was taken.
