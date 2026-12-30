# Wide-angle zoom lens, 8 elements, 1 to 1.54142 mm

- lens: US4484799A/example-2
- source: US4484799A
- example: EXAMPLE 2 in text.md
- type: wide-angle zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.54142
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle zoom lens". It
has 8 elements with spherical surfaces only. The focal length is 1 to 1.54142 mm. The table gives 2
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
| 1 | 1 | 0.9522 | 1.29152 |
| 2 | 1.54142 | 0.176157 | 1.63446 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.457523 | 0.054412 | 1.80518 / 25.5 | element 1 |
| 2 | 0.673023 | 0.309465 | air |  |
| 3 | -33.777967 | 0.04761 | 1.77252 / 49.6 | element 2 |
| 4 | 1.09634 | 0.017003 | air |  |
| 5 | 0.939638 | 0.161874 | 1.80518 / 25.5 | element 3 |
| 6 | 11.51461 | d6 | air |  |
| 7 | 3.10274 | 0.062913 | 1.6968 / 55.6 | element 4 |
| 8 | -3.020367 | 0.006802 | air |  |
| 9 | 0.773743 | 0.076176 | 1.734 / 51.3 | element 5 |
| 10 | 4.482 | 0.176458 | air |  |
| 11 | -1.555655 | 0.19044 | 1.80518 / 25.5 | element 6 |
| 12 | 0.849853 | 0.057132 | air |  |
| 13 | -3.772288 | 0.076176 | 1.77252 / 49.6 | element 7 |
| 14 | -0.749117 | 0.006802 | air |  |
| 15 | -6.937206 | 0.076176 | 1.72342 / 38 | element 8 |
| 16 | -3.101834 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | EXAMPLE 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.29152 | mm | 0.006 | printed | EXAMPLE 2 in text.md |
| f_2 | focal length | position 2 | 1.54142 | mm | 0.00617 | printed | EXAMPLE 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.63446 | mm | 0.00924852 | printed | EXAMPLE 2 in text.md |
| fg1 | focal length of the front group, surfaces 1 to 6 |  | -1.867598 |  | 0.001 | printed | EXAMPLE 2 in text.md |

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
