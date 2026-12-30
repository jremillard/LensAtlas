# Scan lens for several laser colors, 4 elements, f about 950 mm

- lens: US6084698A/table-16
- source: US6084698A
- example: Table 16 in text.md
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
- Stop: 50 in front of surface 1, as printed in the patent.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 20 mm for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -62.15 | 7.75 | 1.62 / 63 |  |
| 2 | -57.06 | 3 | air |  |
| 3 | -55.15 | 3.9 | 1.55 / 49 |  |
| 4 | -68.15 | 1 | air |  |
| 5 | -366.85 | 12 | 1.62 / 63 |  |
| 6 | -95.99 | 3.1 | air |  |
| 7 | -100.95 | 3.9 | 1.61 / 44 |  |
| 8 | -241.69 | 1072.4 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the paraxial focus |  | 1072.4 | mm | 64 | printed | Table 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices have only two decimals. A lens this weak (about 1 m focal length) is a small
  difference of strong surfaces, so rounding alone moves the image by several percent. `bf`: the
  table gives 1021 mm, the patent prints 1072.4 mm, 5 percent off. The tolerance is set wide for
  this reason.
- The patent prints 155 for the index of the second lens. The point is lost: it is 1.55. It also
  skips the surface numbers 5 and 6, so its surfaces 7 to 10 are 5 to 8 here.
- The table was read by an AI from the text of the patent and traced before it was taken.
