# Strong magnifying loupe of three plastic lenses, 14x, table III

- lens: US4094585A/table-3
- source: US4094585A
- example: Table III, in text.md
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
| 2 | 54.801 | 5.708 | 1.491 / 57.1 |  |
| 3 | -12.117 | 0.27 | air | asphere |
| 4 | 12.697 | 10.129 | 1.491 / 57.1 |  |
| 5 | -4.457 | 1.397 | 1.590 / 30.8 | asphere |
| 6 | 8.951 | 5.48 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.771 | 2.83861E-05 | 2.21348E-08 | 1.83601E-11 | 1.4648E-14 | 2.34678E-17 |
| 5 | -2.109 | 1.35741E-04 | -2.73921E-06 | 5.13327E-08 | -5.53944E-10 | 2.48168E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.8 | mm | 0.1 | printed | text above table III |
| bf | back focal length |  | 5.48 | mm | 0.06 | printed | table III, BFL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is traced from the eye to the object, as printed. The first distance is the one from the
  eye to the lens; it is printed above the first radius without a name.
- Aperture: a pupil of 5 mm is used, a wide open eye. The patent does not print one.
- Conic constants: the patent uses K in the usual sense.
- G of surface 4 is printed as -.025. With the other sign the picture is sharp to the edge (blur
  below 0.1 mm instead of about 1 mm at 22 degrees), as in table II, where G is positive. The other
  sign is used here.
- Terms with G: the patent gives the surface by a formula that contains its own height, x = (1/2) c
  (K+1) x² + (1/2) c y² - G (c³/2) y⁴. It was turned into the usual terms A4 to A12 with an error
  below 0.0003 mm over the used part.
- The table was read by an AI from the text of the patent and traced before it was taken.
