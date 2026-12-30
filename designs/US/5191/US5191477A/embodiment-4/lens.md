# Zoom viewfinder with an upright image, 0.47 to 1.00

- lens: US5191477A/embodiment-4
- source: US5191477A
- example: Fourth embodiment, tables 7 and 8 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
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

- Object at a distance of 1500 from surface 1.
- Stop: surface 14.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye. Its
  distance is not printed; 15 mm is used.

| position | d2 | d5 |
|---|---|---|
| 1 | 13.37 | 12.28 |
| 2 | 5.88 | 17.76 |
| 3 | 2.26 | 23.41 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.678 | 1.5 | 1.58547 / 29.9 | asphere |
| 2 | 37.624 | d2 | air |  |
| 3 | 15.192 | 3.3 | 1.49176 / 57.4 | asphere |
| 4 | -7 | 1.5 | 1.58547 / 29.9 |  |
| 5 | -10.761 | d5 | air |  |
| 6 | 15 | 1.5 | 1.49176 / 57.4 |  |
| 7 | 14 | 6.95 | air | asphere |
| 8 | 11.933 | 3 | 1.49176 / 57.4 |  |
| 9 | infinity | 3.75 | air |  |
| 10 | infinity | 26.3 | 1.49176 / 57.4 |  |
| 11 | infinity | 2.5 | air |  |
| 12 | 21.527 | 3 | 1.49176 / 57.4 | asphere |
| 13 | -28.4 | 15 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.2920287E-05 | -9.505741E-07 | -1.0556109E-08 | 0 |
| 3 | 0 | -2.6828722E-04 | 4.3591719E-06 | -2.5338686E-07 | 7.9198086E-09 |
| 7 | 0 | -1.8644151E-05 | 4.6113494E-06 | -7.8506128E-08 | 0 |
| 12 | 0 | -4.7365798E-05 | 5.8685949E-07 | -1.3212381E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_change | largest change of the convergence between the positions | at the pupil of the eye | 0 | 1/m | 0.12 | printed | "to keep a constant diopter" in the text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.03 to -1.01 dioptres (1/m; negative: as from an object
  in front of the eye) at the 3 positions. One wrong radius would change that by much more, so it
  checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.04 dioptres of that.
- The object distance is not printed. With an object at 1.5 m the light leaves with the same -1.0
  dioptres at all positions, so 1.5 m is used here (with an infinite distance it would change from
  -0.86 to -0.36).
- The patent prints no magnifications. It only says that the zoom keeps the dioptres constant.
- The same tables are printed in US5309286A, a later patent of the same family.
- The table was read by an AI from the text of the patent and traced before it was taken.
