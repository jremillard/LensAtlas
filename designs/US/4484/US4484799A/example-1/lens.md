# Wide-angle zoom lens, 9 elements, 1 to 1.5045 mm

- lens: US4484799A/example-1
- source: US4484799A
- example: EXAMPLE 1 in text.md
- type: wide-angle zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.5045
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle zoom lens". It
has 9 elements with spherical surfaces only. The focal length is 1 to 1.5045 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 14. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 0.7284.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d18 |
|---|---|---|---|
| 1 | 1 | 0.945759 | 1.399503 |
| 2 | 1.5045 | 0.174965 | 1.714 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.658892 | 0.047288 | 1.72342 / 38 | element 1 |
| 2 | 0.804543 | 0.113491 | air |  |
| 3 | 1.27531 | 0.047288 | 1.80518 / 25.5 | element 2 |
| 4 | 0.786038 | 0.179694 | air |  |
| 5 | 23.849087 | 0.041557 | 1.72342 / 38 | element 3 |
| 6 | 1.21814 | 0.006756 | air |  |
| 7 | 0.923918 | 0.160779 | 1.80518 / 25.5 | element 4 |
| 8 | 22.190507 | d8 | air |  |
| 9 | 1.991961 | 0.05911 | 1.6935 / 53.4 | element 5 |
| 10 | -7.437378 | 0.008181 | air |  |
| 11 | 0.686304 | 0.075661 | 1.744 / 44.9 | element 6 |
| 12 | 2.085653 | 0.149156 | air |  |
| 13 | -1.560376 | 0.141864 | 1.80518 / 25.5 | element 7 |
| 14 | 0.845674 | 0.056746 | air |  |
| 15 | -2.832972 | 0.075661 | 1.744 / 44.9 | element 8 |
| 16 | -0.733727 | 0.006755 | air |  |
| 17 | -8.332682 | 0.056746 | 1.6779 / 55.5 | element 9 |
| 18 | -1.867355 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | EXAMPLE 1 in text.md |
| f_2 | focal length | position 2 | 1.5045 | mm | 0.00602 | printed | EXAMPLE 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.714 | mm | 0.009027 | printed | EXAMPLE 1 in text.md |
| fg1 | focal length of the front group, surfaces 1 to 8 |  | -1.920277 |  | 0.001 | printed | EXAMPLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text names a frame of 24 x 36 mm for a focal length of 29.7 mm at the short end. Half
  the diagonal, 21.63 mm, is 0.7284 in the units of the table.
- The table prints the index of a glass one line lower, beside the second surface of each element.
  So read, the focal lengths, back focal lengths and the focal length of the front group come out as
  printed.
- Lengths are in units of the shortest focal length.
- The back focal length at the short end is printed as 1.3955. The table gives 1.3995: two digits
  were changed round.
- The table was read by an AI from the text of the patent and traced before it was taken.
