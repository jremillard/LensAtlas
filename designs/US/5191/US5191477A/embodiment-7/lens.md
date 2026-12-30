# Zoom viewfinder with an upright image, 0.46 to 1.00

- lens: US5191477A/embodiment-7
- source: US5191477A
- example: Seventh embodiment, tables 13 and 14 in text.md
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
- Stop: surface 13.
- Aperture: 2 mm diameter at the stop. The patent does not print it.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye. Its
  distance is not printed; 15 mm is used.

| position | d2 | d6 | d8 |
|---|---|---|---|
| 1 | 12.7 | 8.65 | 11.05 |
| 2 | 5.54 | 14.09 | 10.81 |
| 3 | 2.2 | 21.69 | 8.51 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.359 | 1.5 | 1.58547 / 29.9 | asphere |
| 2 | 26.212 | d2 | air |  |
| 3 | 12.492 | 3.3 | 1.49176 / 57.4 | asphere |
| 4 | -7.286 | 0.2 | air |  |
| 5 | -7 | 1.5 | 1.58547 / 29.9 |  |
| 6 | -10.779 | d6 | air |  |
| 7 | -18.981 | 1.5 | 1.49176 / 57.4 | asphere |
| 8 | -15 | d8 | air |  |
| 9 | 13.624 | 33 | 1.49176 / 57.4 |  |
| 10 | infinity | 2.5 | air |  |
| 11 | 18.255 | 3 | 1.49176 / 57.4 | asphere |
| 12 | -39.998 | 15 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.2376227E-05 | -3.2361366E-06 | 4.8463827E-08 | 0 |
| 3 | 0 | -3.0091925E-04 | 1.4163289E-05 | -1.4973784E-06 | 6.5656513E-08 |
| 7 | 0 | -6.5451842E-05 | -4.3859191E-06 | 6.7094806E-08 | 0 |
| 11 | 0 | -6.5181575E-05 | 1.1367382E-06 | -2.184529E-08 | 0 |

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
- Real rays through a pupil of 2 mm diameter leave within 0.06 dioptres of that.
- The object distance is not printed. With an object at 1.5 m the light leaves with the same -1.0
  dioptres at all positions, so 1.5 m is used here (with an infinite distance it would change from
  -0.86 to -0.36).
- The patent prints no magnifications. It only says that the zoom keeps the dioptres constant.
- The same tables are printed in US5309286A, a later patent of the same family.
- A_6 of surface 7 is printed as -0.43859191E-5 here and with a plus sign in US5309286A. Used here:
  minus, as in the sister embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
