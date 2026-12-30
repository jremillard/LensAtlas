# Strong magnifying loupe of three plastic lenses, 14x, table VII

- lens: US4094585A/table-7
- source: US4094585A
- example: Table VII, in text.md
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
| 2 | 29.341 | 6.924 | 1.491 / 57.1 |  |
| 3 | -13.877 | 0.27 | air | asphere |
| 4 | 14.118 | 10.639 | 1.491 / 57.1 | asphere |
| 5 | -4.576 | 1.397 | 1.590 / 30.8 | asphere |
| 6 | 8.903 | 4.74 | air | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -1.47 |
| 4 | 0.07 |
| 5 | -1.618 |
| 6 | 0.015 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.8 | mm | 0.1 | printed | text above table VII |
| bf | back focal length |  | 4.74 | mm | 0.06 | printed | table VII, BFL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is traced from the eye to the object, as printed. The first distance is the one from the
  eye to the lens; it is printed above the first radius without a name.
- Aperture: a pupil of 5 mm is used, a wide open eye. The patent does not print one.
- Conic constants: the patent uses K in the usual sense.
- The table was read by an AI from the text of the patent and traced before it was taken.
