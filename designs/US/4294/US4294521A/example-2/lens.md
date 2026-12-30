# Zoom lens, 8 elements, 1 to 1.4129 mm

- lens: US4294521A/example-2
- source: US4294521A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.4129
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Rear stop type zoom lens". It has 8
elements with spherical surfaces only. The focal length is 1 to 1.4129 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 16, at the distance s16 in the table, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | s16 | d16 |
|---|---|---|---|---|
| 1 | 1 | 0.652306 | 0.026303 | 0.983864 |
| 2 | 1.4129 | 0.026303 | 0.204343 | 1.1619 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.469859 | 0.042084 | 1.6668 / 33.1 | element 1 |
| 2 | 1.968508 | 0.111389 | air |  |
| 3 | -3.052796 | 0.036824 | 1.51633 / 64 | element 2 |
| 4 | 2.379244 | 0.060974 | air |  |
| 5 | 6.985912 | 0.08946 | 1.80518 / 25.5 | element 3 |
| 6 | -2.586222 | d6 | air |  |
| 7 | 0.855443 | 0.072317 | 1.62041 / 60.3 | element 4 |
| 8 | 2.323628 | 0.005261 | air |  |
| 9 | 0.541836 | 0.095136 | 1.62041 / 60.3 | element 5 |
| 10 | 1.961966 | 0.005261 | air |  |
| 11 | 0.465534 | 0.069411 | 1.6968 / 55.6 | element 6 |
| 12 | 0.823975 | 0.028607 | air |  |
| 13 | 3.067231 | 0.065981 | 1.80518 / 25.5 | element 7 |
| 14 | 0.349174 | 0.051509 | air |  |
| 15 | 47.595852 | 0.040222 | 1.80518 / 25.5 | element 8 |
| 16 | -1.361446 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 1.4129 | mm | 0.00565 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.98387 | mm | 0.00394 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.16191 | mm | 0.00465 | printed | lens table of Example 2 in text.md |
| f_front | focal length of the front group | surfaces 1 to 6 | -2.22887 | mm | 0.0178 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the iris stands still behind the lens, and both groups move. Its distance from surface 16 is
  printed for the two ends of the zoom range.
- Aperture: the text only says that a lens of 37 to 55 mm for a camera with 35 mm film can be built
  from these examples with f/3.8.
