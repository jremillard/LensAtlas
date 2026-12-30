# Zoom projection lens, 1.15 times

- lens: US6542311B2/embodiment-2
- source: US6542311B2
- example: Table 2, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 25.8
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
- Half field: 25.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d4 | d8 | d12 | d14 |
|---|---|---|---|---|---|
| 1 | inf | 0.257 | 0.285 | 0.206 | 0.312 |
| 2 | inf | 0.198 | 0.247 | 0.335 | 0.28 |
| 3 | inf | 0.151 | 0.215 | 0.457 | 0.235 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.452 | 0.046 | 1.65844 / 50.9 |  |
| 2 | 0.654 | 0.253 | air |  |
| 3 | -1.656 | 0.046 | 1.51633 / 64.1 |  |
| 4 | 4.095 | d4 | air |  |
| 5 | 6.635 | 0.142 | 1.77250 / 49.6 |  |
| 6 | -2.169 | 0.008 | air |  |
| 7 | 1.208 | 0.166 | 1.80610 / 40.9 |  |
| 8 | -152.27 | d8 | air |  |
| 9 | -7.254 | 0.035 | 1.80518 / 25.4 |  |
| 10 | 1.919 | 0.003 | air |  |
| 11 | 2.118 | 0.134 | 1.62041 / 60.3 |  |
| 12 | -1.508 | d12 | air |  |
| 13 | 1.493 | 0.035 | 1.48749 / 70.2 |  |
| 14 | 0.776 | d14 | air |  |
| 15 | -0.475 | 0.038 | 1.80518 / 25.4 |  |
| 16 | 2.972 | 0.281 | 1.58913 / 61.1 |  |
| 17 | -0.72 | 0.008 | air |  |
| 18 | -21.862 | 0.194 | 1.83481 / 42.7 |  |
| 19 | -1.405 | 0.008 | air |  |
| 20 | 2.424 | 0.198 | 1.83400 / 37.2 |  |
| 21 | -4.617 | 0.2 | air |  |
| 22 | infinity | 1.009 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.0450981 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 |
| f_3 | focal length | position 3 | 1.15 | mm | 0.0046 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The field is that of the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
