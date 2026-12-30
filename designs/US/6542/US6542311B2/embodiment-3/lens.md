# Zoom projection lens, 1.15 times

- lens: US6542311B2/embodiment-3
- source: US6542311B2
- example: Table 3, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 29.3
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
- Half field: 29.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d10 | d14 | d16 |
|---|---|---|---|---|---|
| 1 | inf | 0.266 | 0.282 | 0.132 | 0.353 |
| 2 | inf | 0.205 | 0.249 | 0.275 | 0.302 |
| 3 | inf | 0.158 | 0.218 | 0.407 | 0.249 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.917 | 0.182 | 1.51633 / 64.1 |  |
| 2 | 4.24 | 0.008 | air |  |
| 3 | 1.705 | 0.05 | 1.80400 / 46.6 |  |
| 4 | 0.722 | 0.33 | air |  |
| 5 | -3.201 | 0.05 | 1.48749 / 70.2 |  |
| 6 | 1.812 | d6 | air |  |
| 7 | 10.702 | 0.138 | 1.84666 / 23.9 |  |
| 8 | -3.168 | 0.008 | air |  |
| 9 | 1.197 | 0.226 | 1.71300 / 53.9 |  |
| 10 | -6.481 | d10 | air |  |
| 11 | -18.579 | 0.038 | 1.75520 / 27.5 |  |
| 12 | 1.682 | 0.003 | air |  |
| 13 | 1.863 | 0.144 | 1.48749 / 70.2 |  |
| 14 | -1.403 | d14 | air |  |
| 15 | 1.893 | 0.038 | 1.71300 / 53.9 |  |
| 16 | 0.927 | d16 | air |  |
| 17 | -0.474 | 0.042 | 1.80518 / 25.4 |  |
| 18 | 2.715 | 0.317 | 1.57135 / 53.0 |  |
| 19 | -0.741 | 0.008 | air |  |
| 20 | -19.751 | 0.275 | 1.80400 / 46.6 |  |
| 21 | -1.196 | 0.008 | air |  |
| 22 | 2.357 | 0.238 | 1.77250 / 49.6 |  |
| 23 | -6.755 | 0.4 | air |  |
| 24 | infinity | 1.144 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.06368278 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 |
| f_3 | focal length | position 3 | 1.15 | mm | 0.0046 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The field is that of the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
