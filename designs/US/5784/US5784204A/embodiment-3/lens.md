# Zoom viewfinder, angular magnification 0.305 to 0.535

- lens: US5784204A/embodiment-3
- source: US5784204A
- example: Embodiment 3 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 26.65 to 14.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Samsung Aerospace Industries, Ltd.: the eye looks through it and sees the scene
0.305 to 0.535 times as large as without it. The patent's title is "Variable magnification
viewfinder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.1 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.305 | 26.65 | 5.973 | 2.076 | 4.34 |
| 2 | 0.428 | 18.55 | 2.427 | 7.353 | 2.551 |
| 3 | 0.535 | 14.2 | 0.8 | 10.606 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.109 | 0.8 | 1.49176 / 57.4 | element 1 |
| 2 | 13.995 | d2 | air |  |
| 3 | 9.214 | 2.4 | 1.49176 / 57.4 | element 2, asphere |
| 4 | -12.697 | d4 | air |  |
| 5 | infinity | 1.86 | 1.49176 / 57.4 | element 3 |
| 6 | -6.629 | d6 | air | asphere |
| 7 | -7 | 1 | 1.49176 / 57.4 | element 4 |
| 8 | -7.93 | 0.8 | air |  |
| 9 | infinity | 0.75 | 1.5168 / 64.2 | element 5 |
| 10 | infinity | 0.55 | 1.5168 / 64.2 | element 6 |
| 11 | infinity | 0.95 | air |  |
| 12 | infinity | 27.2 | 1.49176 / 57.2 | element 7 |
| 13 | infinity | 0.2 | 1.5168 / 64.2 | element 8 |
| 14 | infinity | 3.3 | air |  |
| 15 | infinity | 0 | air |  |
| 16 | 26.562 | 4 | 1.49176 / 57.4 | element 9, asphere |
| 17 | -21.06 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.5674809254 | -9.062392257513E-04 | 3.696955047015E-05 | -2.717427325575E-06 | 6.40075723323E-08 |
| 6 | -6.5443932084 | -9.594690874559E-04 | 2.3377605906E-05 | 2.862749166846E-07 | 1.495605052993E-08 |
| 16 | -9.2058469713 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length of the first lens | surfaces 1 to 2 | -35.128 | mm | 0.28 | printed | Table 10, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness of the table, 17 mm (EP), is the distance to the pupil of the eye.
- The text repeats the magnifications 0.32 to 0.57 of the first embodiment. This lens gives 0.305 to
  0.535, so they are not expected values here.
- The table prints A8 of surface 3 as +0.2717427E-05. The other two embodiments have a minus sign
  there, and with it the pencils of the wide-angle position are sharp within 1.6 dioptres at 22
  degrees instead of 10, so the minus sign is used.
- The light leaves with 0.0, -0.1, 0.0 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
