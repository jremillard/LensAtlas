# Zoom lens, 13 elements, 5.5 to 51 mm, f/1.2 to 1.4

- lens: US5371630A/example-2
- source: US5371630A
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 51
- f_number: 1.2 to 1.4
- half_field_deg: 27.7 to 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kabushiki Kaisha from the patent "Zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 5.5 to 51 mm at f/1.2 to 1.4, with a half field of
27.7 to 3.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 5.5 | 1.2 | 27.7 | 0.8 | 25.01 | 1.34 | 3.993712 |
| 2 | 23 | 1.3 | 7.2 | 18.12 | 3.75 | 5.27 | 3.996836 |
| 3 | 51 | 1.4 | 3.2 | 22.83 | 2.73 | 1.59 | 3.984007 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.256 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 27.396 | 5.89 | 1.60311 / 60.7 | element 2 |
| 3 | 669.507 | 0.1 | air |  |
| 4 | 26.958 | 4.75 | 1.6968 / 55.5 | element 3 |
| 5 | 75.727 | d5 | air |  |
| 6 | 27.699 | 1 | 1.804 / 46.6 | element 4 |
| 7 | 6.482 | 3.84 | air |  |
| 8 | -19.95 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 23.984 | 0.1 | air |  |
| 10 | 14.127 | 3.7 | 1.84666 / 23.8 | element 6 |
| 11 | 68.467 | d11 | air |  |
| 12 | -21.916 | 1 | 1.60397 / 56.3 | element 7 |
| 13 | 335.735 | d13 | air |  |
| 14 | -453.143 | 3.35 | 1.7725 / 49.6 | element 8 |
| 15 | -15.461 | 0.1 | air |  |
| 16 | 18.349 | 2.7 | 1.7725 / 49.6 | element 9 |
| 17 | -156.922 | 1.42 | air |  |
| 18 | -22.627 | 1 | 1.84666 / 23.8 | element 10 |
| 19 | -146.286 | 1.2 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 | stop |
| 21 | infinity | 8.3 | air |  |
| 22 | 11.599 | 2.6 | 1.53818 / 47.8 | element 11 |
| 23 | -47.134 | 0.1 | air |  |
| 24 | 30.517 | 0.8 | 1.84666 / 23.8 | element 12 |
| 25 | 7.243 | 1.55 | air |  |
| 26 | 13.972 | 1.51 | 1.7725 / 49.6 | element 13 |
| 27 | -45.354 | 1.9 | air |  |
| 28 | infinity | 4.7 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 23 | mm | 0.092 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 51 | mm | 0.204 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the flat plate in the fourth lens group stands at the position of the
  diaphragm.
