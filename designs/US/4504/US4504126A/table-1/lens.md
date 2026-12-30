# F-theta lens of a laser printer, 4 elements, f = 870 mm

- lens: US4504126A/table-1
- source: US4504126A
- example: Table I
- type: scan lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 870
- wavelength_um: 0.5876
- reading: AI

## Description

A long lens that focuses a fan of 22 laser beams on the drum of a machine that makes printing
plates. A turning mirror in front of it sweeps the beams over 24 inches. From the patent "Digital
plate maker system and method".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/8 for drawings.
- Field: image heights up to 304.8.
- Image plane: the last thickness is the paraxial image distance, because no distance is printed in
  the table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -161.744 | 15 | 1.617 / 36.6 |  |
| 2 | infinity | 6.97 | air |  |
| 3 | -216.311 | 28.871 | 1.523 / 58.6 |  |
| 4 | -213.119 | 0.2 | air |  |
| 5 | -2575.204 | 18.06 | 1.523 / 58.6 |  |
| 6 | -264.288 | 0.2 | air |  |
| 7 | infinity | 13 | 1.523 / 58.6 |  |
| 8 | -265.847 | 1079.782 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 870 | mm | 3.48 | printed | text before Table I ("scaled to a focal length of 870 millimeters") |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror in front of the lens. Its distance is not printed.
- Field: the scan line is 24 inches (610 mm) long, about 20 degrees to each side.
- The text says that the image is 870 mm from the lens. The table gives 1079.8 mm for light from far
  away. In the machine another lens stands 1190 mm in front, so the light is not parallel there; the
  text gives no more details.
- Indexes are printed for the d line. The wavelength of the laser is not used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
