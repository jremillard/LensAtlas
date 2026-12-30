# Laser scanning lens, 3 elements

- lens: US6388791B2/example-1
- source: US6388791B2
- example: First example, Table 1 (surfaces 7 to 12), in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Hitachi, made of three lenses. The table runs from the
turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The wavelength of the index is not printed.

## System

- Object at infinity.
- Stop: 31 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.3 | 6 | 1.498 |  |
| 2 | -1960 | 4.2 | air |  |
| 3 | -215 | 10.5 | 1.498 |  |
| 4 | -47.1 | 0.9 | air |  |
| 5 | 479 | 10.7 | 1.498 |  |
| 6 | -77.2 | 254.3 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface, on the drum |  | 254.3 | mm | 1.5 | printed | Table 1, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Second example: the same scanning lens, with another collimator.
- The radii are printed with three digits only.
- Check over the whole scan up to 30 degrees on both sides: along the scan line the focus stays
  within 1.0 mm of the drum.
- The table was read by an AI from the text of the patent and traced before it was taken.
