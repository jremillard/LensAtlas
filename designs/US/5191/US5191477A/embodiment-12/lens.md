# Zoom viewfinder with an upright image, 0.48 to 1.35

- lens: US5191477A/embodiment-12
- source: US5191477A
- example: Twelfth embodiment, tables 23 and 24 in text.md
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
- Stop: surface 12.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye. Its
  distance is not printed; 15 mm is used.

| position | d2 | d5 |
|---|---|---|
| 1 | 32.51 | 5.99 |
| 2 | 5.38 | 24.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.292 | 1.8 | 1.49176 / 57.4 | asphere |
| 2 | 32.878 | d2 | air |  |
| 3 | 21.66 | 5 | 1.49176 / 57.4 | asphere |
| 4 | -7.769 | 2 | 1.80518 / 25.4 |  |
| 5 | -12.047 | d5 | air |  |
| 6 | 14.072 | 3 | 1.49176 / 57.4 |  |
| 7 | 10.481 | 22.7 | air |  |
| 8 | 15.44 | 42 | 1.49176 / 57.4 |  |
| 9 | infinity | 2.5 | air |  |
| 10 | 12.765 | 5.4 | 1.49176 / 57.4 | asphere |
| 11 | 78.585 | 15 | air | asphere |
| 12 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -3.4786192 | 0 | -4.1446806E-07 | 4.437658E-09 |
| 3 | -1.7642562 | -4.2529237E-05 | 3.0444362E-07 | 1.2533558E-08 |
| 10 | 0.30562449 | 7.9880176E-05 | 1.0716974E-07 | 6.0035087E-09 |
| 11 | 0 | 2.3461768E-04 | 4.435336E-07 | 1.9874932E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_change | largest change of the convergence between the positions | at the pupil of the eye | 0 | 1/m | 0.12 | printed | "to keep a constant diopter" in the text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.05 to -0.02 dioptres (1/m; negative: as from an object
  in front of the eye) at the 2 positions. One wrong radius would change that by much more, so it
  checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.03 dioptres of that.
- The patent prints no magnifications. It only says that the zoom keeps the dioptres constant.
- The same tables are printed in US5309286A, a later patent of the same family.
- The table was read by an AI from the text of the patent and traced before it was taken.
