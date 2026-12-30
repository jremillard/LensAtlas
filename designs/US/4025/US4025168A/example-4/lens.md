# Camera lens, 10 elements, 100 mm, f/1.4

- lens: US4025168A/example-4
- source: US4025168A
- example: Example 4 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle photographic lens".
It has 10 elements with spherical surfaces only. The focal length is 100 mm at f/1.4, with a half
field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 8.1635 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 277.551 | 27.225 | 1.50378 / 66.8 | element 1 |
| 2 | 1639.988 | 0.408 | air |  |
| 3 | 134.694 | 9.225 | 1.56873 / 63.1 | element 2 |
| 4 | 63.474 | 31.592 | air |  |
| 5 | 187.755 | 7.388 | 1.51823 / 59 | element 3 |
| 6 | 65.483 | 22.449 | air |  |
| 7 | infinity | 4.898 | 1.51633 / 64.1 | element 4 |
| 8 | infinity | 6.531 | air |  |
| 9 | 246.939 | 57.143 | 1.80518 / 25.4 | element 5 |
| 10 | -453.148 | 16.327 | air |  |
| 11 | 1755.101 | 40.816 | 1.7859 / 44.1 | element 6 |
| 12 | -131.478 | 0.408 | air |  |
| 13 | -246.939 | 7.878 | 1.80518 / 25.4 | element 7 |
| 14 | 176.858 | 14.041 | air |  |
| 15 | -649.13 | 6.122 | 1.80518 / 25.4 | element 8 |
| 16 | 163.265 | 34.694 | 1.7725 / 49.7 | element 9 |
| 17 | -147.092 | 0.408 | air |  |
| 18 | 298.396 | 20.408 | 1.83481 | element 10 |
| 19 | -486.238 | 150.855 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 150.855 | mm | 0.3 | printed | Example 4 in text.md |
| f_a | focal length of groups 1 to 3 | surfaces 1 to 8 | -124.595 | mm | 0.3 | printed | Example 4 in text.md |
| f_b | focal length of groups 1 to 5 | surfaces 1 to 14 | -304.599 | mm | 0.8 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 7 and 8 are the filter.
- Stop: the text says that the diaphragm is between the fourth and the fifth lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
