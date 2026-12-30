# Viewfinder, 9 elements, angular magnification 0.333 to 1

- lens: US5028125A/embodiment-1
- source: US5028125A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 31.7 to 11.6
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Ricoh Company, Ltd. from the patent "Zoom finder of real image type". It has 9
elements, 8 of the surfaces are aspheric. The angular magnification is 0.333 to 1. The table gives 3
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
| 1 | 0.33335 | 31.7 | 0.468 | 9.989 |
| 2 | 0.69988 | 16.8 | 6.324 | 4.133 |
| 3 | 1.00005 | 11.6 | 9.705 | 0.751 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -373.355 | 1 | 1.4919 / 57.4 | element 1 |
| 2 | 10.418 | 1.5 | air | asphere |
| 3 | 9.276 | 4 | 1.4919 / 57.4 | element 2, asphere |
| 4 | -13.943 | d4 | air | asphere |
| 5 | -84.688 | 1 | 1.4919 / 57.4 | element 3 |
| 6 | 5.417 | 2.6 | air | asphere |
| 7 | -4.951 | 1 | 1.4919 / 57.4 | element 4, asphere |
| 8 | -7.141 | d8 | air |  |
| 9 | 73.892 | 3 | 1.4919 / 57.4 | element 5 |
| 10 | -22.934 | 0.2 | air |  |
| 11 | 31.886 | 3 | 1.4919 / 57.4 | element 6 |
| 12 | -46.922 | 0.2 | air |  |
| 13 | 19.556 | 4 | 1.4919 / 57.4 | element 7 |
| 14 | -27.181 | 24.143 | air | asphere |
| 15 | infinity | 20 | 1.5168 / 64.2 | element 8 |
| 16 | infinity | 0.2 | air |  |
| 17 | 33.906 | 3.5 | 1.4919 / 57.4 | element 9, asphere |
| 18 | -17.495 | 0 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -1.966 | 0 | 0 |
| 3 | -0.12 | 4.527E-05 | -4.278E-06 |
| 4 | -10.892 | 6.833E-06 | -1.035E-06 |
| 6 | -1.536 | 0 | 0 |
| 7 | -0.55 | 0 | 0 |
| 14 | -42.198 | 0 | 0 |
| 17 | -10.056 | 0 | 0 |
| 18 | -3.303 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1_f2 | focal length of lens group 1 divided by that of lens group 2, absolute value | surfaces 1 to 4 and 5 to 8 | 2.75 |  | 0.01 | printed | table of the conditions in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The eye point is not printed. The angular magnification follows from the table and is not printed.
- The picture inside the finder lies 15.11 mm behind surface 14 at the wide end.
- Embodiment 4 of the patent is the same lens with space 14 changing too (see text.md); it is not
  filed again.
- With the printed numbers the light leaves with 0, -2.1, 0 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
