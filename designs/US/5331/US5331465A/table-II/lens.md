# Macro lens for a television camera, 9 elements, 75 mm

- lens: US5331465A/table-II
- source: US5331465A
- example: Table II in text.md
- type: macro lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 75.006 to 106.61
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Fuji Photo Optical Co., Ltd. from the patent "Macro lens". It has 10 elements with
spherical surfaces only. The focal length is 75.006 to 106.61 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: 14.8 behind surface 5, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 3.3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d10 | d18 |
|---|---|---|---|---|
| 1 | 75.006 | infinity | 3.749 | 0.00250825 |
| 2 | 106.61 | 228.53 | 33.843 | 0.004158023 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.371 | 7.8 | 1.692 / 50.6 | element 1 |
| 2 | 130.006 | 0.2 | air |  |
| 3 | 32.884 | 7.8 | 1.62041 / 60.3 | element 2 |
| 4 | 155.189 | 2.6 | 1.6134 / 43.8 | element 3 |
| 5 | 17.47 | 22.8 | air |  |
| 6 | -16.545 | 2.6 | 1.60342 / 38 | element 4 |
| 7 | 3248.23 | 8 | 1.56907 / 71.3 | element 5 |
| 8 | -21.273 | 0.2 | air |  |
| 9 | 157.512 | 8 | 1.6935 / 53.4 | element 6 |
| 10 | -69.888 | d10 | air |  |
| 11 | -50.838 | 3 | 1.6134 / 43.8 | element 7 |
| 12 | 37.091 | 9.12 | air |  |
| 13 | 467.288 | 2.29 | 1.64 / 60.1 | element 8 |
| 14 | -103.52 | 0.65 | air |  |
| 15 | 85.556 | 5.98 | 1.64 / 60.1 | element 9 |
| 16 | -45.369 | 3.57 | air |  |
| 17 | infinity | 55.5 | 1.51633 / 64.1 | element 10 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | position 2 | -0.3667 |  | 0.0005 | printed | Table II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies at the rear face of the glass block (surface 18), as the table wants.
- The text puts the stop between the first and the second group (surfaces 5 and 6), without a
  number. It prints the angle of the chief ray at an image height of 3.30 mm: +0°23' for a far
  object and -0°09' for the closest one. They put the stop 13.9 and 15.8 mm behind surface 5; the
  mean is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
