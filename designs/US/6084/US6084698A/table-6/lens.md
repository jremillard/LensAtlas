# Scan lens for several laser colors, 4 elements, f about 870 mm

- lens: US6084698A/table-6
- source: US6084698A
- example: Table 6 in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.514
- reading: AI

## Description

A lens behind the scanning mirror of a laser scanner, 4 single lenses with a long focal length of
about one meter. It is corrected so that beams of different colors land at the same height, from 400
to 680 nm and beyond. The remaining color error along the axis is left to the collimating lens in
front of the mirror, which saves half of the lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 514 nm, as printed. The text does not name the line of the Abbe number.

## System

- Object at infinity.
- Stop: 30 in front of surface 1, as printed in the patent.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 20 mm for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -63.1 | 7.8 | 1.62 / 63 |  |
| 2 | -44.38 | 0.7 | air |  |
| 3 | -43.7 | 3.9 | 1.55 / 49 |  |
| 4 | -71.59 | 1 | air |  |
| 5 | -741.06 | 7.8 | 1.62 / 63 |  |
| 6 | -181.65 | 3.1 | air |  |
| 7 | -245.97 | 3.9 | 1.62 / 44 |  |
| 8 | -543.8 | 1063.1 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the paraxial focus |  | 1063.1 | mm | 150 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices have only two decimals. A lens this weak (about 1 m focal length) is a small
  difference of strong surfaces, so rounding alone moves the image by several percent. `bf`: the
  table gives 929 mm, the patent prints 1063.1 mm, 13 percent off. The tolerance is set wide for
  this reason.
- Even with all indices at the edge of their rounding `bf` reaches only 1036 mm, so one more number
  may be slightly wrong. Table 7 is nearly the same lens with a denser last glass; it comes within 2
  percent of its printed image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
