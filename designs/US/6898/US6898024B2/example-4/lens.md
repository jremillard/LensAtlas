# Objective for blue-laser discs with a thin element against coma, NA 0.75, example 4

- lens: US6898024B2/example-4
- source: US6898024B2
- example: Example 4, in text.md
- type: optical disc lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.0
- wavelength_um: 0.405
- reading: AI

## Description

The optics of a disc drive by Pentax and Hitachi for a violet laser. A nearly flat plate with weak
aspheric faces stands in front of the objective. When it is tilted it adds coma and so cancels the
error of a tilted disc. Here the objective has seven lenses and the disc no cover layer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The patent prints no Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 12.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.5066 | coma compensating element, asphere |
| 2 | infinity | 1.75 | air | asphere |
| 3 | 33.4 | 4 | 1.4464 |  |
| 4 | -10.7 | 1 | 1.5343 |  |
| 5 | -120 | 0.1 | air |  |
| 6 | 9.49 | 6 | 1.4464 |  |
| 7 | -10.7 | 1 | 1.5343 |  |
| 8 | 120 | 0.1 | air |  |
| 9 | 6.37 | 2.5 | 1.5072 |  |
| 10 | 11.68 | 0.1 | air |  |
| 11 | 3.43 | 2.5 | 1.5072 |  |
| 12 | 2.94 | 0.47 | air |  |
| 13 | 6.59 | 1.5 | 1.6053 |  |
| 14 | 11.57 | 0.7 | air |  |

Materials are index at 405 nm.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | -1E-05 |
| 2 | 0 | -1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.032 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: 2 x focal length x printed numerical aperture (0.75).
- The patent marks no stop. The first surface is taken.
- Table 8 prints only the two faces of the coma compensating element. All other faces are spheres.
- The table was read by an AI from the text of the patent and traced before it was taken.
