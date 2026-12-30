# Zoom viewfinder with an upright image, 0.47 to 1.00

- lens: US5191477A/embodiment-5
- source: US5191477A
- example: Fifth embodiment, tables 9 and 10 in text.md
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
| 1 | 13.45 | 12.2 |
| 2 | 5.87 | 17.75 |
| 3 | 2.2 | 23.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.476 | 1.5 | 1.58547 / 29.9 | asphere |
| 2 | 27.151 | d2 | air |  |
| 3 | 13.734 | 3.3 | 1.49176 / 57.4 | asphere |
| 4 | -7 | 1.5 | 1.58547 / 29.9 |  |
| 5 | -11.689 | d5 | air |  |
| 6 | 120 | 1.5 | 1.49176 / 57.4 | asphere |
| 7 | -120 | 6.95 | air |  |
| 8 | 13.588 | 3 | 1.49176 / 57.4 |  |
| 9 | infinity | 3.75 | air |  |
| 10 | infinity | 26.3 | 1.49176 / 57.4 |  |
| 11 | infinity | 2.5 | air |  |
| 12 | 16.879 | 3 | 1.49176 / 57.4 | asphere |
| 13 | -43.101 | 15 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.4292204E-05 | -4.2429243E-06 | 5.9642354E-08 | 0 |
| 3 | 0 | -2.638289E-04 | 8.1871518E-07 | 8.9020255E-07 | -5.9867404E-08 |
| 6 | 0 | -4.5709111E-05 | -1.5261692E-06 | 2.7601909E-08 | 0 |
| 12 | 0 | -6.4118803E-05 | 1.1370907E-06 | -2.1739471E-08 | 0 |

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
- Real rays through a pupil of 2 mm diameter leave within 0.02 dioptres of that.
- The object distance is not printed. With an object at 1.5 m the light leaves with the same -1.0
  dioptres at all positions, so 1.5 m is used here (with an infinite distance it would change from
  -0.86 to -0.36).
- The patent prints no magnifications. It only says that the zoom keeps the dioptres constant.
- The same tables are printed in US5309286A, a later patent of the same family.
- The table was read by an AI from the text of the patent and traced before it was taken.
