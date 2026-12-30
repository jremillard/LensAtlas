# Scan lens for several laser colors, 5 elements, f about 960 mm

- lens: US6084698A/table-10
- source: US6084698A
- example: Table 10 in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.514
- reading: AI

## Description

A lens behind the scanning mirror of a laser scanner, 5 single lenses with a long focal length of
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
| 1 | -63.26 | 6 | 1.62 / 63 |  |
| 2 | -59.32 | 3 | air |  |
| 3 | -42.69 | 3.9 | 1.55 / 49 |  |
| 4 | -45.79 | 1.9 | air |  |
| 5 | 2995.25 | 6 | 1.56 / 61 |  |
| 6 | -7000.22 | 3 | air |  |
| 7 | -585.12 | 7.8 | 1.62 / 63 |  |
| 8 | -119.37 | 3.1 | air |  |
| 9 | -111.22 | 3.9 | 1.61 / 44 |  |
| 10 | -398.23 | 1045.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the paraxial focus |  | 1045.5 | mm | 63 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices have only two decimals. A lens this weak (about 1 m focal length) is a small
  difference of strong surfaces, so rounding alone moves the image by several percent. `bf`: the
  table gives 1002 mm, the patent prints 1045.5 mm, 4 percent off. The tolerance is set wide for
  this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
