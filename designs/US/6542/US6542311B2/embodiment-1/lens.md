# Zoom projection lens, 1.1 times

- lens: US6542311B2/embodiment-1
- source: US6542311B2
- example: Table 1, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 29.4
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
- Half field: 29.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d4 | d8 | d12 | d14 |
|---|---|---|---|---|---|
| 1 | inf | 0.441 | 0.335 | 0.29 | 0.302 |
| 2 | inf | 0.394 | 0.309 | 0.38 | 0.286 |
| 3 | inf | 0.351 | 0.285 | 0.472 | 0.261 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.416 | 0.051 | 1.80400 / 46.6 |  |
| 2 | 0.795 | 0.313 | air |  |
| 3 | -3.798 | 0.051 | 1.51633 / 64.1 |  |
| 4 | 1.782 | d4 | air |  |
| 5 | 3.647 | 0.249 | 1.71300 / 53.9 |  |
| 6 | -2.315 | 0.008 | air |  |
| 7 | 1.513 | 0.161 | 1.78472 / 25.7 |  |
| 8 | 6.706 | d8 | air |  |
| 9 | -11.765 | 0.038 | 1.84666 / 23.8 |  |
| 10 | 1.611 | 0.003 | air |  |
| 11 | 1.745 | 0.154 | 1.63854 / 55.4 |  |
| 12 | -1.641 | d12 | air |  |
| 13 | 1.404 | 0.038 | 1.62299 / 58.2 |  |
| 14 | 0.826 | d14 | air |  |
| 15 | -0.534 | 0.042 | 1.80518 / 25.4 |  |
| 16 | 4.242 | 0.309 | 1.51633 / 64.1 |  |
| 17 | -0.76 | 0.008 | air |  |
| 18 | -32.755 | 0.265 | 1.77250 / 49.6 |  |
| 19 | -1.258 | 0.008 | air |  |
| 20 | 2.815 | 0.218 | 1.83400 / 37.2 |  |
| 21 | -6.295 | 0.3 | air |  |
| 22 | infinity | 1.167 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.08063645 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The field is that of the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
