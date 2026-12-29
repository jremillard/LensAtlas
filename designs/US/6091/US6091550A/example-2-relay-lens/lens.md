# Illumination relay lens for a projector with reflective liquid crystal panels

- lens: US6091550A/example-2-relay-lens
- source: US6091550A
- example: example 2, illumination relay optical system OP2, table 4, in text.md
- type: projector condenser
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The lighting lens of a projector with reflective liquid crystal panels, by Minolta. It takes the
many small lamp images that a lens array makes and forms their picture in the stop of the projection
lens. The table runs from the lens array to that stop.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12.38 | 1.51680 / 64.20 |  |
| 2 | -119.5912 | 150.18 | air |  |
| 3 | 85.9609 | 10.16 | 1.71300 / 53.93 |  |
| 4 | 5730.3306 | 19.8 | air |  |
| 5 | 38.1844 | 6.78 | 1.61293 / 36.96 |  |
| 6 | 27.3687 | 10.56 | air |  |
| 7 | 65.383 | 10 | 1.80518 / 25.43 |  |
| 8 | 191.6355 | 3.61 | air |  |
| 9 | 40.0556 | 14.51 | 1.80518 / 25.43 |  |
| 10 | 272.4766 | 32.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 32.5 | mm | 0.13 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the lamp image made by the second lens array, 8 mm in front of surface 1. The image
  is the aperture stop of the projection lens of example 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
