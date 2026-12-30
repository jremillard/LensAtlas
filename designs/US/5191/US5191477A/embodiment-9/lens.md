# Zoom viewfinder with an upright image, 0.46 to 0.99

- lens: US5191477A/embodiment-9
- source: US5191477A
- example: Ninth embodiment, tables 17 and 18 in text.md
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

| position | d2 | d5 | d7 |
|---|---|---|---|
| 1 | 12.38 | 9.69 | 10.53 |
| 2 | 5.38 | 14.32 | 11.03 |
| 3 | 2.2 | 22.84 | 7.55 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.827 | 1.5 | 1.58547 / 29.9 | asphere |
| 2 | 26.439 | d2 | air |  |
| 3 | 12.986 | 3.3 | 1.49176 / 57.4 | asphere |
| 4 | -7 | 1.5 | 1.58547 / 29.9 |  |
| 5 | -10.521 | d5 | air |  |
| 6 | -11.518 | 1.5 | 1.49176 / 57.4 | asphere |
| 7 | -10.5 | d7 | air |  |
| 8 | 13.717 | 33 | 1.49176 / 57.4 |  |
| 9 | infinity | 2.5 | air |  |
| 10 | 19.331 | 3 | 1.49176 / 57.4 | asphere |
| 11 | -35.864 | 15 | air |  |
| 12 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.8745023E-05 | -3.7964182E-06 | 6.9728217E-08 | 0 |
| 3 | 0 | -3.2983553E-04 | 1.137736E-05 | -1.3250893E-06 | 6.568092E-08 |
| 6 | 0 | -1.0818782E-04 | -3.4471067E-06 | 3.1924624E-08 | 0 |
| 10 | 0 | -6.0110881E-05 | 1.0250677E-06 | -1.8196969E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_change | largest change of the convergence between the positions | at the pupil of the eye | 0 | 1/m | 0.12 | printed | "to keep a constant diopter" in the text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.04 to -1.00 dioptres (1/m; negative: as from an object
  in front of the eye) at the 3 positions. One wrong radius would change that by much more, so it
  checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.04 dioptres of that.
- The object distance is not printed. With an object at 1.5 m the light leaves with the same -1.0
  dioptres at all positions, so 1.5 m is used here (with an infinite distance it would change from
  -0.86 to -0.36).
- The patent prints no magnifications. It only says that the zoom keeps the dioptres constant.
- The same tables are printed in US5309286A, a later patent of the same family.
- The radius of surface 8 is printed as -13.717 here and as 13.717 in US5309286A. Used here: 13.717.
  Only with it the magnifications are those of the other embodiments.
- A_8 of surface 10 is printed as -0.18196969E-7 here and as -0.118196969E-6 in US5309286A. Used
  here: the first; it has the usual number of digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
