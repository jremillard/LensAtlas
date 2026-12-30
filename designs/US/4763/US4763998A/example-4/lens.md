# Zoom lens, 14 elements, 1 to 5.52 mm, f/1.25 to 1.75

- lens: US4763998A/example-4
- source: US4763998A
- example: Numerical Example 4 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.52
- f_number: 1.25 to 1.75
- half_field_deg: 25.8 to 5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 14 elements with
spherical surfaces only. The focal length is 1 to 5.52 mm at f/1.25 to 1.75, with a half field of
25.8 to 5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.25 | 25.8 | 0.1609 | 3.0545 | 1.4262 | 0.4587 | 0.801763 |
| 2 | 2.73 | not given | not given | 1.6699 | 1.5455 | 0.7754 | 1.1096 | 0.7945975 |
| 3 | 5.52 | 1.75 | 5 | 2.3304 | 0.885 | 0.1155 | 1.7695 | 0.8084649 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.2954 | 0.2173 | 1.80518 / 25.4 | element 1 |
| 2 | 5.0694 | 0.6941 | 1.51633 / 64.1 | element 2 |
| 3 | -9.998 | 0.0181 | air |  |
| 4 | 3.1081 | 0.3561 | 1.63854 / 55.4 | element 3 |
| 5 | 7.8559 | d5 | air |  |
| 6 | -11.2545 | 0.1207 | 1.7859 / 44.2 | element 4 |
| 7 | 1.8052 | 0.3458 | air |  |
| 8 | -3.2227 | 0.1086 | 1.60311 / 60.7 | element 5 |
| 9 | 1.9118 | 0.3803 | 1.84666 / 23.9 | element 6 |
| 10 | 9.5983 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 8.0065 | 0.4467 | 1.65844 / 50.9 | element 7 |
| 13 | -3.2508 | 0.0181 | air |  |
| 14 | 3.3195 | 0.6157 | 1.65844 / 50.9 | element 8 |
| 15 | -2.656 | 0.1207 | 1.84666 / 23.9 | element 9 |
| 16 | -81.1255 | d16 | air |  |
| 17 | -1.9997 | 0.1207 | 1.51633 / 64.1 | element 10 |
| 18 | 11.5917 | 0.9102 | air |  |
| 19 | 8.9981 | 0.4225 | 1.65844 / 50.9 | element 11 |
| 20 | -2.6952 | 0.0181 | air |  |
| 21 | 2.5713 | 0.1207 | 1.84666 / 23.9 | element 12 |
| 22 | 1.3604 | 0.1418 | air |  |
| 23 | 2.2585 | 0.4587 | 1.6968 / 55.5 | element 13 |
| 24 | -7.1526 | 0.2414 | air |  |
| 25 | infinity | 0.664 | 1.51633 / 64.1 | element 14 |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.25 | printed | Numerical Example 4 in text.md |
| f_2 | focal length | position 2 | 2.73 | mm | 0.25 | printed | Numerical Example 4 in text.md |
| f_3 | focal length | position 3 | 5.52 | mm | 0.25 | printed | Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths calculated from the spaces are up to 4.4 % longer or shorter than the printed
  ones, although every group has its printed focal length and the image stays in its place within 1
  % of the short focal length. The spaces are kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
