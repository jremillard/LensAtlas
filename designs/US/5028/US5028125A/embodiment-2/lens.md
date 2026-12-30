# Viewfinder, 10 elements, angular magnification 0.334 to 1

- lens: US5028125A/embodiment-2
- source: US5028125A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 31.7 to 11.6
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Ricoh Company, Ltd. from the patent "Zoom finder of real image type". It has 10
elements, 8 of the surfaces are aspheric. The angular magnification is 0.334 to 1. The table gives 3
positions.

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

| position | angular magnification | half field (deg) | d4 | d8 |
|---|---|---|---|---|
| 1 | 0.33439 | 31.7 | 0.415 | 10.318 |
| 2 | 0.70474 | 16.8 | 6.638 | 4.092 |
| 3 | 1.00318 | 11.6 | 10.23 | 0.503 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.017 | 1 | 1.4919 / 57.4 | element 1 |
| 2 | 9.133 | 1.5 | air | asphere |
| 3 | 11.23 | 3 | 1.4919 / 57.4 | element 2, asphere |
| 4 | -14.204 | d4 | air | asphere |
| 5 | -41.035 | 1 | 1.4919 / 57.4 | element 3 |
| 6 | 8.041 | 2.7 | air | asphere |
| 7 | -8.695 | 1 | 1.4919 / 57.4 | element 4, asphere |
| 8 | -26.375 | d8 | air |  |
| 9 | 52.353 | 4 | 1.4919 / 57.4 | element 5, asphere |
| 10 | -27.838 | 0.2 | air |  |
| 11 | 29.681 | 4 | 1.4919 / 57.4 | element 6 |
| 12 | -39.543 | 5 | air |  |
| 13 | 21.944 | 4 | 1.4919 / 57.4 | element 7, asphere |
| 14 | -41.046 | 27.77 | air | asphere |
| 15 | infinity | 25 | 1.5168 / 64.2 | element 8 |
| 16 | infinity | 0.2 | air |  |
| 17 | 38.741 | 3.5 | 1.4919 / 57.4 | element 9 |
| 18 | -104.732 | 0.2 | air |  |
| 19 | 18.819 | 1.5 | 1.4919 / 57.4 | element 10 |
| 20 | 49.456 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.666 | 0 | 0 |
| 3 | -0.0411 | -3.97E-06 | -2.225E-07 |
| 4 | -9.893 | 0 | 0 |
| 6 | -1.941 | 0 | 0 |
| 7 | -1.135 | 0 | 0 |
| 9 | -19.606 | 0 | 0 |
| 13 | -3.373 | 0 | 0 |
| 14 | -44.249 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1_f2 | focal length of lens group 1 divided by that of lens group 2, absolute value | surfaces 1 to 4 and 5 to 8 | 2.824 |  | 0.01 | printed | table of the conditions in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The eye point is not printed. The angular magnification follows from the table and is not printed.
- The picture inside the finder lies 15.84 mm behind surface 14 at the wide end.
- Embodiment 5 of the patent is the same lens with space 14 changing too (see text.md); it is not
  filed again.
- With the printed numbers the light leaves with -0.11, -2, -0.11 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
