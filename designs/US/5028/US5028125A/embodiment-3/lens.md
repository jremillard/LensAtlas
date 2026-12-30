# Viewfinder, 9 elements, angular magnification 0.401 to 1.2

- lens: US5028125A/embodiment-3
- source: US5028125A
- example: Embodiment 3 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 31.7 to 11.6
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Ricoh Company, Ltd. from the patent "Zoom finder of real image type". It has 9
elements, 8 of the surfaces are aspheric. The angular magnification is 0.401 to 1.2. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d6 |
|---|---|---|---|---|
| 1 | 0.40094 | 31.7 | 0.166 | 19.311 |
| 2 | 0.81998 | 16.9 | 9.683 | 9.794 |
| 3 | 1.20282 | 11.6 | 15.177 | 4.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.464 | 5 | 1.4919 / 57.4 | element 1 |
| 2 | -38.555 | d2 | air | asphere |
| 3 | 27.569 | 1 | 1.4919 / 57.4 | element 2 |
| 4 | 10.897 | 2.7 | air | asphere |
| 5 | -13.532 | 1 | 1.4919 / 57.4 | element 3, asphere |
| 6 | 46.727 | d6 | air |  |
| 7 | 64.477 | 4 | 1.4919 / 57.4 | element 4, asphere |
| 8 | -31.676 | 0.2 | air | asphere |
| 9 | 32.734 | 5 | 1.4919 / 57.4 | element 5 |
| 10 | -36.582 | 0.2 | air |  |
| 11 | 29.365 | 4 | 1.4919 / 57.4 | element 6 |
| 12 | -39.029 | 21.497 | air | asphere |
| 13 | infinity | 25 | 1.5168 / 64.2 | element 7 |
| 14 | infinity | 0.2 | air |  |
| 15 | -166.45 | 3.5 | 1.4919 / 57.4 | element 8, asphere |
| 16 | -17.612 | 0.2 | air | asphere |
| 17 | 17.233 | 1.5 | 1.4919 / 57.4 | element 9 |
| 18 | 33.868 | 0 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -13.459 |
| 4 | -1.767 |
| 5 | -2.662 |
| 7 | -15.814 |
| 8 | -2.155 |
| 12 | -50.618 |
| 15 | -158.155 |
| 16 | -3.747 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1_f2 | focal length of lens group 1 divided by that of lens group 2, absolute value | surfaces 1 to 2 and 3 to 6 | 3.077 |  | 0.01 | printed | table of the conditions in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The eye point is not printed. The angular magnification follows from the table and is not printed.
- The picture inside the finder lies 15.45 mm behind surface 12 at the wide end.
- Embodiment 6 of the patent is the same lens with space 12 changing too (see text.md); it is not
  filed again.
- The text prints the index of the prism as 1.51168 with ν 64.2. It is 1.5168 as in the other
  embodiments. The difference changes the light that leaves by less than 0.1 dioptre.
- With the printed numbers the light leaves with -0.099, -1.5, -0.099 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
