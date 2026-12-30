# Wide-angle zoom lens, 8 elements, 1 to 1.53634 mm

- lens: US4484799A/example-4
- source: US4484799A
- example: EXAMPLE 4 in text.md
- type: wide-angle zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.53634
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle zoom lens". It
has 8 elements with spherical surfaces only. The focal length is 1 to 1.53634 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 0.7284.
- Image plane at the printed distance, the last thickness.

| position | focal length | d6 | d16 |
|---|---|---|---|
| 1 | 1 | 0.9329701 | 1.286045 |
| 2 | 1.53634 | 0.174217 | 1.620254 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.419097 | 0.053812 | 1.80518 / 25.5 | element 1 |
| 2 | 0.667306 | 0.306057 | air |  |
| 3 | -21.296539 | 0.047088 | 1.744 / 44.9 | element 2 |
| 4 | 1.000975 | 0.016816 | air |  |
| 5 | 0.892106 | 0.1648 | 1.80518 / 25.5 | element 3 |
| 6 | 11.4008 | d6 | air |  |
| 7 | 3.956883 | 0.089799 | 1.72 / 50.3 | element 4 |
| 8 | -2.745535 | 0.006727 | air |  |
| 9 | 0.73595 | 0.101907 | 1.72 / 50.3 | element 5 |
| 10 | 5.354656 | 0.132849 | air |  |
| 11 | -1.590186 | 0.235429 | 1.80518 / 25.5 | element 6 |
| 12 | 0.822319 | 0.037669 | air |  |
| 13 | -2.850234 | 0.075 | 1.77252 / 49.6 | element 7 |
| 14 | -0.723278 | 0.006727 | air |  |
| 15 | -18.87196 | 0.047086 | 1.72342 / 38 | element 8 |
| 16 | -4.339623 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | EXAMPLE 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.286045 | mm | 0.006 | printed | EXAMPLE 4 in text.md |
| f_2 | focal length | position 2 | 1.53634 | mm | 0.00615 | printed | EXAMPLE 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.620254 | mm | 0.00921804 | printed | EXAMPLE 4 in text.md |
| fg1 | focal length of the front group, surfaces 1 to 6 |  | -1.867352 |  | 0.001 | printed | EXAMPLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text names a frame of 24 x 36 mm for a focal length of 29.7 mm at the short end. Half
  the diagonal, 21.63 mm, is 0.7284 in the units of the table.
- The table prints the index of a glass one line lower, beside the second surface of each element.
  So read, the focal lengths, back focal lengths and the focal length of the front group come out as
  printed.
- Lengths are in units of the shortest focal length.
- The patent skips the numbers r_3 and r_4, because this example has one negative lens less in
  front. The surfaces are numbered through here: surface 3 is r_5, and so on.
- The table was read by an AI from the text of the patent and traced before it was taken.
