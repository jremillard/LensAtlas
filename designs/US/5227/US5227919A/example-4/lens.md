# Projection zoom lens, 11 elements, 140.01 to 259.99 mm, f/3.9 to 4.6

- lens: US5227919A/example-4
- source: US5227919A
- example: Example 4 in text.md
- type: projection zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 140.01 to 259.99
- f_number: 3.9 to 4.6
- half_field_deg: 21.4 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements
with spherical surfaces only. The focal length is 140.01 to 259.99 mm at f/3.9 to 4.6, with a half
field of 21.4 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 140.01 | 3.9 | 21.4 | 6.23 | 37.7 | 23.36 | 185.4972 |
| 2 | 189.51 | not given | not given | 20.52 | 21.29 | 15.87 | 195.1096 |
| 3 | 259.99 | 4.6 | 11.9 | 30.04 | 2.99 | 7.55 | 212.2095 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.696 | 3.2 | 1.81265 / 25.4 | element 1 |
| 2 | 50.219 | 12.79 | 1.62689 / 47.1 | element 2 |
| 3 | -590.691 | d3 | air |  |
| 4 | -706.949 | 2.2 | 1.71615 / 53.8 | element 3 |
| 5 | 72.496 | 3.93 | air |  |
| 6 | -224.446 | 2.2 | 1.60548 / 60.7 | element 4 |
| 7 | 46.077 | 4.87 | 1.85501 / 23.9 | element 5 |
| 8 | 119.532 | d8 | air |  |
| 9 | 162.095 | 3.81 | 1.69979 / 55.5 | element 6 |
| 10 | -333.989 | 0.2 | air |  |
| 11 | 83.83 | 5.42 | 1.71615 / 53.8 | element 7 |
| 12 | 208.463 | 4.39 | air |  |
| 13 | -73.865 | 2.5 | 1.76859 / 26.5 | element 8 |
| 14 | -944.471 | d14 | air |  |
| 15 | 290.201 | 2.5 | 1.85501 / 23.9 | element 9 |
| 16 | 148.542 | 2.73 | air |  |
| 17 | -382.859 | 4.13 | 1.69979 / 55.5 | element 10 |
| 18 | -93.367 | 0.2 | air |  |
| 19 | -607.675 | 4.47 | 1.69979 / 55.5 | element 11 |
| 20 | -99.475 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 140.01 | mm | 0.56 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 189.51 | mm | 0.758 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 259.99 | mm | 1.04 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the thickness of surface 8 before the index of the lens in front of it. Read as:
  the lens between surfaces 7 and 8 has the index 1.85501, the space behind surface 8 changes.
- Misprint corrected: the radius of surface 6 is -224.446, the patent text has -244.446. With it all
  three printed focal lengths follow within 0.01 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
