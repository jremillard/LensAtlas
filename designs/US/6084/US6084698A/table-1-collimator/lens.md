# Collimating lens for a scanner with several laser colors, f about 397 mm

- lens: US6084698A/table-1-collimator
- source: US6084698A
- example: Table 1, collimating lens, in text.md
- type: collimator lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.514
- reading: AI

## Description

The lens in front of the scanning mirror: it makes the light of a point source parallel. It has just
as much color error along the axis as the scan lens of the same table has the other way, so that all
colors are sharp in one plane.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 514 nm, as printed. The text does not name the line of the Abbe number.

## System

- Object at a distance of 400 from surface 1.
- Stop: not given. Use surface 4. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 20 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 791.5 | 3 | 1.61 / 44.3 | element 1 |
| 2 | 129.6 | 0.02 | air |  |
| 3 | 139.2 | 5 | 1.62 / 63.5 | element 2 |
| 4 | -309.5 | 100 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| source_distance | distance of the light source from surface 1 for parallel light |  | 400 | mm | 8 | printed | Table 1 in text.md, first row of the second part |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table begins with BE and 400.0 and ends with BL, the opening of the scanner: the light comes
  from the source, 400 mm in front of the lens.
- The indices have only two decimals; the table gives 394 mm for the source distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
