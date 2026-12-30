# Strong magnifying loupe of three plastic lenses, 14x, table VI

- lens: US4094585A/table-6
- source: US4094585A
- example: Table VI, in text.md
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
| 2 | 84.545 | 5.621 | 1.491 / 57.1 |  |
| 3 | -11.187 | 0.27 | air | asphere |
| 4 | 12.822 | 9.212 | 1.491 / 57.1 |  |
| 5 | -5.421 | 1.397 | 1.590 / 30.8 | asphere |
| 6 | 10.052 | 6.537 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.735 | 3.64277E-05 | 3.85466E-08 | 4.62129E-11 | 4.79564E-14 | 1.4926E-16 |
| 5 | -2.203 | 2.12048E-04 | -3.49405E-06 | 5.94635E-08 | -6.06456E-10 | 2.62888E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.8 | mm | 0.1 | printed | text above table VI |
| bf | back focal length |  | 6.537 | mm | 0.06 | printed | table VI, BFL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is traced from the eye to the object, as printed. The first distance is the one from the
  eye to the lens; it is printed above the first radius without a name.
- Aperture: a pupil of 5 mm is used, a wide open eye. The patent does not print one.
- Conic constants: the patent uses K in the usual sense.
- G of surface 4 is printed as -.069. With the other sign the picture is sharp to the edge (blur
  below 0.1 mm instead of about 1 mm at 22 degrees), as in table II, where G is positive. The other
  sign is used here.
- Terms with G: the patent gives the surface by a formula that contains its own height, x = (1/2) c
  (K+1) x² + (1/2) c y² - G (c³/2) y⁴. It was turned into the usual terms A4 to A12 with an error
  below 0.0003 mm over the used part.
- The table was read by an AI from the text of the patent and traced before it was taken.
