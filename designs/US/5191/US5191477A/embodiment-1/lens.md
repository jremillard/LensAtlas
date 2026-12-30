# Zoom viewfinder with an upright image, 0.47 to 1.00

- lens: US5191477A/embodiment-1
- source: US5191477A
- example: First embodiment, tables 1 and 2 in text.md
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
- Stop: surface 15.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye. Its
  distance is not printed; 15 mm is used.

| position | d2 | d6 |
|---|---|---|
| 1 | 13.26 | 12.19 |
| 2 | 5.81 | 17.64 |
| 3 | 2.2 | 23.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.013 | 1.5 | 1.58547 / 29.9 | asphere |
| 2 | 33.463 | d2 | air |  |
| 3 | 13.673 | 3.3 | 1.49176 / 57.4 | asphere |
| 4 | -7.256 | 0.2 | air |  |
| 5 | -7 | 1.5 | 1.58547 / 29.9 |  |
| 6 | -11.034 | d6 | air |  |
| 7 | -19.052 | 1.5 | 1.49176 / 57.4 | asphere |
| 8 | -15 | 6.95 | air |  |
| 9 | 13.709 | 3 | 1.49176 / 57.4 |  |
| 10 | infinity | 3.75 | air |  |
| 11 | infinity | 26.3 | 1.49176 / 57.4 |  |
| 12 | infinity | 2.5 | air |  |
| 13 | 21.654 | 3 | 1.49176 / 57.4 | asphere |
| 14 | -28.198 | 15 | air |  |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.1101361E-05 | -3.9813684E-06 | 7.8130552E-08 | 0 |
| 3 | 0 | -2.4114614E-04 | 1.1163578E-06 | 1.3819852E-07 | -4.1407594E-09 |
| 7 | 0 | -4.7466504E-05 | -3.767323E-06 | 6.0119323E-08 | 0 |
| 13 | 0 | -5.2471938E-05 | 7.5801586E-07 | -1.4781965E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_change | largest change of the convergence between the positions | at the pupil of the eye | 0 | 1/m | 0.12 | printed | "to keep a constant diopter" in the text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.03 to -1.00 dioptres (1/m; negative: as from an object
  in front of the eye) at the 3 positions. One wrong radius would change that by much more, so it
  checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.01 dioptres of that.
- The object distance is not printed. With an object at 1.5 m the light leaves with the same -1.0
  dioptres at all positions, so 1.5 m is used here (with an infinite distance it would change from
  -0.86 to -0.36).
- The patent prints no magnifications. It only says that the zoom keeps the dioptres constant.
- The same tables are printed in US5309286A, a later patent of the same family.
- The table was read by an AI from the text of the patent and traced before it was taken.
