# Strong magnifying loupe of three plastic lenses, 14x, table I

- lens: US4094585A/table-1
- source: US4094585A
- example: Table I, in text.md
- type: loupe
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 22.0
- wavelength_um: 0.5876
- reading: AI

## Description

A magnifying loupe for reading microfilm, with 13 to 14 times magnification. Usual loupes of this
strength need six or more lenses for a flat and wide picture. This one has only three, made of
plastic, because some of its faces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 5.
- Half field: 22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 21 | air | stop, pupil of the eye |
| 2 | 28.371 | 7.077 | 1.491 / 57.1 |  |
| 3 | -13.176 | 0.27 | air | asphere |
| 4 | 11.331 | 8.052 | 1.491 / 57.1 | asphere |
| 5 | -14.218 | 1.397 | 1.590 / 30.8 |  |
| 6 | 6.291 | 6 | air | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -1.748 |
| 4 | -0.435 |
| 6 | -0.614 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.8 | mm | 0.1 | printed | text above table I |
| bf | back focal length |  | 6 | mm | 0.06 | printed | table I, BFL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is traced from the eye to the object, as printed. The first distance is the one from the
  eye to the lens; it is printed above the first radius without a name.
- Aperture: a pupil of 5 mm is used, a wide open eye. The patent does not print one.
- Conic constants: the patent uses K in the usual sense.
- K of surface 3 is printed as .435 in the table and as -.435 in claim 11. Only the negative value
  gives a sharp picture at the edge (0.02 mm instead of 0.4 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
