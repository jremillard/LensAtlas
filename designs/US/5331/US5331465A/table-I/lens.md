# Macro lens for a television camera, 9 elements, 75 mm

- lens: US5331465A/table-I
- source: US5331465A
- example: Table I in text.md
- type: macro lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 74.987 to 105.62
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Fuji Photo Optical Co., Ltd. from the patent "Macro lens". It has 11 elements with
spherical surfaces only. The focal length is 74.987 to 105.62 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: 12.8 behind surface 5, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 3.3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d10 | d19 |
|---|---|---|---|---|
| 1 | 74.987 | infinity | 3.302 | 0.07111043 |
| 2 | 105.62 | 229.12 | 33.35 | 0.1022668 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.489 | 7.8 | 1.692 / 50.6 | element 1 |
| 2 | 125.98 | 0.2 | air |  |
| 3 | 31.708 | 7.8 | 1.6223 / 53.1 | element 2 |
| 4 | -718.251 | 2.6 | 1.6134 / 43.8 | element 3 |
| 5 | 17.187 | 22.8 | air |  |
| 6 | -17.887 | 2.6 | 1.60342 / 38 | element 4 |
| 7 | -174.54 | 8 | 1.56907 / 71.3 | element 5 |
| 8 | -22.556 | 0.2 | air |  |
| 9 | 118.921 | 8 | 1.56907 / 71.3 | element 6 |
| 10 | -60.202 | d10 | air |  |
| 11 | -73.592 | 3 | 1.6134 / 43.8 | element 7 |
| 12 | 34.094 | 9.75 | air |  |
| 13 | infinity | 2.4 | 1.6228 / 56.9 | element 8 |
| 14 | -133.779 | 1.41 | air |  |
| 15 | 55.049 | 5.22 | 1.6228 / 56.9 | element 9 |
| 16 | -55.049 | 10.74 | air |  |
| 17 | infinity | 33 | 1.60859 / 46.4 | element 10 |
| 18 | infinity | 13.2 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | position 2 | -0.3667 |  | 0.0005 | printed | Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies at the rear face of the glass block (surface 19), as the table wants.
- The radius of surface 5 is printed as 17.887, the digits of the next radius. Used here: 17.187.
  With it the image falls on the rear face at both focus positions, the magnification is 0.3665
  (printed: 0.3667) and the focal length is 75.0 mm, as in the other two lenses.
- The text puts the stop between the first and the second group (surfaces 5 and 6), without a
  number. It prints the angle of the chief ray at an image height of 3.30 mm: +0°19' for a far
  object and -0°15' for the closest one. They put the stop 12.7 and 13.0 mm behind surface 5; the
  mean is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
