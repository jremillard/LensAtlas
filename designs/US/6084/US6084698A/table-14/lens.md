# Scan lens for several laser colors, 5 elements, f about 920 mm

- lens: US6084698A/table-14
- source: US6084698A
- example: Table 14 in text.md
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
| 1 | -143.89 | 6 | 1.62 / 63 |  |
| 2 | -117.01 | 10 | air |  |
| 3 | -50.31 | 3.9 | 1.55 / 49 |  |
| 4 | -52.93 | 1 | air |  |
| 5 | -122.6 | 6 | 1.56 / 61 |  |
| 6 | -1239.61 | 3 | air |  |
| 7 | -3464.52 | 20 | 1.62 / 63 |  |
| 8 | -76.05 | 3.1 | air |  |
| 9 | -75.42 | 3.9 | 1.61 / 44 |  |
| 10 | -147.57 | 1093.2 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the paraxial focus |  | 1093.2 | mm | 100 | printed | Table 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices have only two decimals. A lens this weak (about 1 m focal length) is a small
  difference of strong surfaces, so rounding alone moves the image by several percent. `bf`: the
  table gives 1004 mm, the patent prints 1093.2 mm, 8 percent off. The tolerance is set wide for
  this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
