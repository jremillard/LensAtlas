# Scan lens for several laser colors, 4 elements, f about 1220 mm

- lens: US6084698A/table-1
- source: US6084698A
- example: Table 1 in text.md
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
- Stop: 40 in front of surface 1, as printed in the patent.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 20 mm for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -78.6 | 10 | 1.62 / 63 |  |
| 2 | -63.3 | 0.9 | air |  |
| 3 | -64.2 | 5 | 1.55 / 49 |  |
| 4 | -86.6 | 1.3 | air |  |
| 5 | -633.2 | 10 | 1.62 / 63 |  |
| 6 | -147.5 | 4 | air |  |
| 7 | -129.1 | 5 | 1.61 / 44 |  |
| 8 | -300.7 | 1370.4 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the paraxial focus |  | 1370.4 | mm | 84 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices have only two decimals. A lens this weak (about 1 m focal length) is a small
  difference of strong surfaces, so rounding alone moves the image by several percent. `bf`: the
  table gives 1298 mm, the patent prints 1370.4 mm, 5 percent off. The tolerance is set wide for
  this reason.
- The collimating lens printed in the same table is in table-1-collimator. It compensates the color
  error of this lens along the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
