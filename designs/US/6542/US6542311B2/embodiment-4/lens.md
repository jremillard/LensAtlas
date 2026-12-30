# Zoom projection lens, 1.15 times

- lens: US6542311B2/embodiment-4
- source: US6542311B2
- example: Table 4, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 27.4
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens for projectors with liquid crystal panels. The table runs from the screen to the
panel. The flat glass at the end stands for the color prism. By Fuji Photo Optical (Fujinon).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 27.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d4 | d8 | d12 | d14 |
|---|---|---|---|---|---|
| 1 | inf | 0.562 | 0.29 | 0.245 | 0.335 |
| 2 | inf | 0.484 | 0.248 | 0.394 | 0.307 |
| 3 | inf | 0.424 | 0.21 | 0.53 | 0.268 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.63 | 0.05 | 1.51633 / 64.1 |  |
| 2 | 0.772 | 0.282 | air |  |
| 3 | -35.369 | 0.05 | 1.62041 / 60.3 |  |
| 4 | 1.447 | d4 | air |  |
| 5 | 2.85 | 0.218 | 1.71300 / 53.9 |  |
| 6 | -2.3 | 0.008 | air |  |
| 7 | 1.437 | 0.148 | 1.80518 / 25.4 |  |
| 8 | 3.913 | d8 | air |  |
| 9 | -11.753 | 0.038 | 1.84666 / 23.8 |  |
| 10 | 1.808 | 0.003 | air |  |
| 11 | 1.96 | 0.151 | 1.51633 / 64.1 |  |
| 12 | -1.493 | d12 | air |  |
| 13 | 1.548 | 0.038 | 1.67003 / 47.3 |  |
| 14 | 0.852 | d14 | air |  |
| 15 | -0.518 | 0.042 | 1.75520 / 27.5 |  |
| 16 | 3.996 | 0.324 | 1.51633 / 64.1 |  |
| 17 | -0.741 | 0.008 | air |  |
| 18 | 686.762 | 0.268 | 1.71300 / 53.9 |  |
| 19 | -1.29 | 0.008 | air |  |
| 20 | 2.461 | 0.222 | 1.80610 / 40.9 |  |
| 21 | -7.87 | 0.42 | air |  |
| 22 | infinity | 1.145 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.0161131 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 |
| f_3 | focal length | position 3 | 1.15 | mm | 0.0046 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The field is that of the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
