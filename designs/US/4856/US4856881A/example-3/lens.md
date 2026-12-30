# Photographic lens, 8 elements, 13.3 mm, f/1.4

- lens: US4856881A/example-3
- source: US4856881A
- example: Example 3 in text.md
- type: photographic lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.3
- f_number: 1.4
- half_field_deg: 22.45
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Canon Kabushiki Kaisha from the patent "Photographic lens of long back focal
length". It has 8 elements with spherical surfaces only. The focal length is 13.3 mm at f/1.4, with
a half field of 22.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.37 | 3.7 | 1.80518 / 25.4 | element 1 |
| 2 | -1299.57 | 0.15 | air |  |
| 3 | 47.17 | 1.9 | 1.804 / 46.6 | element 2 |
| 4 | 15.07 | 20.92 | air |  |
| 5 | -12.68 | 3.35 | 1.51633 / 64.1 | element 3 |
| 6 | -31.75 | 9.94 | air |  |
| 7 | infinity | 2.7 | air | stop |
| 8 | -1222.08 | 4.4 | 1.7725 / 49.6 | element 4 |
| 9 | -37.86 | 0.15 | air |  |
| 10 | 20.72 | 4.3 | 1.60311 / 60.7 | element 5 |
| 11 | 116.61 | 1.69 | air |  |
| 12 | 152.75 | 1.7 | 1.84666 / 23.9 | element 6 |
| 13 | 18.52 | 2.17 | air |  |
| 14 | 87.43 | 3.5 | 1.60311 / 60.7 | element 7 |
| 15 | -42.45 | 0.15 | air |  |
| 16 | 19.55 | 3.7 | 1.60311 / 60.7 | element 8 |
| 17 | 6470.68 | 14 | air |  |
| 18 | infinity | 5.4 | 1.51633 / 64.1 | filter or cover plate |
| 19 | infinity | 6.141511 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.3 | mm | 0.0532 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the indices of the sixth to ninth lens one line too early. Read as: the lenses
  begin at surfaces 12, 14, 16 and 18, as in the other examples. With this the printed focal length
  of 13.3 mm follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
