# Zoom viewfinder with an upright image, 0.46 to 0.99

- lens: US5191477A/embodiment-2
- source: US5191477A
- example: Second embodiment, tables 3 and 4 in text.md
- type: viewfinder
- elements: 6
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
- Stop: surface 12.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye. Its
  distance is not printed; 15 mm is used.

| position | d2 | d5 |
|---|---|---|
| 1 | 12.86 | 12.19 |
| 2 | 5.73 | 16.98 |
| 3 | 2.25 | 22.01 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.092 | 1.5 | 1.58547 / 29.9 | asphere |
| 2 | 29.403 | d2 | air |  |
| 3 | 12.927 | 3.3 | 1.49176 / 57.4 | asphere |
| 4 | -7 | 1.5 | 1.58547 / 29.9 |  |
| 5 | -10.197 | d5 | air |  |
| 6 | -14 | 1.5 | 1.49176 / 57.4 |  |
| 7 | -15 | 7.5 | air | asphere |
| 8 | 12.719 | 33 | 1.49176 / 57.4 |  |
| 9 | infinity | 2.5 | air |  |
| 10 | 18.751 | 3 | 1.49176 / 57.4 | asphere |
| 11 | -37.918 | 15 | air |  |
| 12 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.1965375E-04 | -6.3955394E-06 | 1.264418E-07 | 0 |
| 3 | 0 | -3.8990414E-04 | 1.1200321E-05 | -1.1791089E-06 | 5.8158491E-08 |
| 7 | 0 | -2.791587E-05 | 6.407092E-06 | -9.0579266E-08 | 0 |
| 10 | 0 | -5.8140847E-05 | 5.3544062E-07 | -1.1759511E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_change | largest change of the convergence between the positions | at the pupil of the eye | 0 | 1/m | 0.12 | printed | "to keep a constant diopter" in the text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.01 dioptres (1/m; negative: as from an object in front
  of the eye) at the 3 positions. One wrong radius would change that by much more, so it checks the
  whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.04 dioptres of that.
- The object distance is not printed. With an object at 1.5 m the light leaves with the same -1.0
  dioptres at all positions, so 1.5 m is used here (with an infinite distance it would change from
  -0.86 to -0.36).
- The patent prints no magnifications. It only says that the zoom keeps the dioptres constant.
- The same tables are printed in US5309286A, a later patent of the same family.
- The table was read by an AI from the text of the patent and traced before it was taken.
