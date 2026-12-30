# Wide-angle zoom lens, 8 elements, 1 to 1.540815 mm

- lens: US4484799A/example-3
- source: US4484799A
- example: EXAMPLE 3 in text.md
- type: wide-angle zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.540815
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle zoom lens". It
has 8 elements with spherical surfaces only. The focal length is 1 to 1.540815 mm. The table gives 2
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
| 1 | 1 | 0.941044 | 1.285346 |
| 2 | 1.540815 | 0.174093 | 1.625488 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.388813 | 0.053774 | 1.80518 / 25.5 | element 1 |
| 2 | 0.667942 | 0.305839 | air |  |
| 3 | -32.080306 | 0.047052 | 1.7859 / 44 | element 2 |
| 4 | 1.0746 | 0.016804 | air |  |
| 5 | 0.926169 | 0.159977 | 1.80518 / 25.5 | element 3 |
| 6 | 11.379693 | d6 | air |  |
| 7 | 3.793155 | 0.062176 | 1.72 / 50.3 | element 4 |
| 8 | -2.792763 | 0.006722 | air |  |
| 9 | 0.734003 | 0.075284 | 1.72 / 50.3 | element 5 |
| 10 | 3.010675 | 0.1895167 | air |  |
| 11 | -1.634778 | 0.188209 | 1.80518 / 25.5 | element 6 |
| 12 | 0.840651 | 0.047052 | air |  |
| 13 | -55.673176 | 0.094104 | 1.77252 / 49.6 | element 7 |
| 14 | -0.814157 | 0.006727 | air |  |
| 15 | -10.696839 | 0.048712 | 1.72342 / 38 | element 8 |
| 16 | -4.99349 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | EXAMPLE 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.285346 | mm | 0.006 | printed | EXAMPLE 3 in text.md |
| f_2 | focal length | position 2 | 1.540815 | mm | 0.00616 | printed | EXAMPLE 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.625488 | mm | 0.00924489 | printed | EXAMPLE 3 in text.md |
| fg1 | focal length of the front group, surfaces 1 to 6 |  | -1.86393 |  | 0.001 | printed | EXAMPLE 3 in text.md |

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
