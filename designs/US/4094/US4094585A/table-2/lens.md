# Strong magnifying loupe of three plastic lenses, 14x, table II

- lens: US4094585A/table-2
- source: US4094585A
- example: Table II, in text.md
- type: loupe
- elements: 3
- surfaces: sphere, even asphere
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
| 1 | infinity | 19 | air | stop, pupil of the eye |
| 2 | 74.729 | 5.683 | 1.491 / 57.1 |  |
| 3 | -11.379 | 0.27 | air | asphere |
| 4 | 12.771 | 9.75 | 1.491 / 57.1 |  |
| 5 | -4.711 | 1.397 | 1.590 / 30.8 | asphere |
| 6 | 9.39 | 5.95 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.717 | 3.49541E-05 | 3.81728E-08 | 4.82649E-11 | 5.16373E-14 | 1.78401E-16 |
| 5 | -2.144 | 1.75688E-04 | -3.37211E-06 | 6.18248E-08 | -6.58561E-10 | 2.92796E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.8 | mm | 0.1 | printed | table II, curvatures |
| bf | back focal length |  | 5.95 | mm | 0.06 | printed | table II, BFL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is traced from the eye to the object, as printed. The first distance is the one from the
  eye to the lens; it is printed above the first radius without a name.
- Aperture: a pupil of 5 mm is used, a wide open eye. The patent does not print one.
- Conic constants: the patent uses K in the usual sense.
- The back focal length is printed as -5.95. The object lies on the far side of the lens, so it is
  +5.95; the table gives 5.95 mm.
- The text prints a focal length of 18.0 mm. The table gives 17.80 mm, and the printed curvatures
  (focal length divided by radius) also belong to 17.8 mm.
- Terms with G: the patent gives the surface by a formula that contains its own height, x = (1/2) c
  (K+1) x² + (1/2) c y² - G (c³/2) y⁴. It was turned into the usual terms A4 to A12 with an error
  below 0.0003 mm over the used part.
- The table was read by an AI from the text of the patent and traced before it was taken.
