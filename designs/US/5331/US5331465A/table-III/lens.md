# Macro lens for a television camera, 9 elements, 75 mm

- lens: US5331465A/table-III
- source: US5331465A
- example: Table III in text.md
- type: macro lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 74.987 to 104.3
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Fuji Photo Optical Co., Ltd. from the patent "Macro lens". It has 10 elements with
spherical surfaces only. The focal length is 74.987 to 104.3 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: 10.4 behind surface 5, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 3.3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d10 | d18 |
|---|---|---|---|---|
| 1 | 74.987 | infinity | 3.749 | -0.01888216 |
| 2 | 104.3 | 227.77 | 33.898 | -0.01752841 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.935 | 7.8 | 1.692 / 50.6 | element 1 |
| 2 | 187.031 | 0.2 | air |  |
| 3 | 34.32 | 7.8 | 1.6228 / 56.9 | element 2 |
| 4 | 100.001 | 2.6 | 1.6134 / 43.8 | element 3 |
| 5 | 17.641 | 22.8 | air |  |
| 6 | -17.775 | 2.6 | 1.60342 / 38 | element 4 |
| 7 | -620.324 | 8 | 1.56907 / 71.3 | element 5 |
| 8 | -22.042 | 0.2 | air |  |
| 9 | 268.749 | 8 | 1.6968 / 56.5 | element 6 |
| 10 | -61.535 | d10 | air |  |
| 11 | -42.82 | 3 | 1.6134 / 43.8 | element 7 |
| 12 | 36.328 | 9.78 | air |  |
| 13 | 450.496 | 2.29 | 1.617 / 62.8 | element 8 |
| 14 | -89.385 | 0 | air |  |
| 15 | 104.389 | 5.98 | 1.617 / 62.8 | element 9 |
| 16 | -40.049 | 11.42 | air |  |
| 17 | infinity | 55.5 | 1.51633 / 64.1 | element 10 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | position 2 | -0.3667 |  | 0.0005 | printed | Table III |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies at the rear face of the glass block (surface 18), as the table wants.
- The radius of surface 3 is printed as 32.320. Used here: 34.320. With it the image falls on the
  rear face at both focus positions, the magnification is 0.3665 (printed: 0.3667) and the focal
  length is 75.0 mm, as in the other two lenses.
- The text puts the stop between the first and the second group (surfaces 5 and 6), without a
  number. It prints the angle of the chief ray at an image height of 3.30 mm: +0°11' for a far
  object and -0°25' for the closest one. They put the stop 11.5 and 9.3 mm behind surface 5; the
  mean is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
