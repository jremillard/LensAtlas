# Zoom lens, 9 elements, 1 to 2.36 mm, f/3.5 to 4.5

- lens: US4190323A/example-1
- source: US4190323A
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.36
- f_number: 3.5 to 4.5
- half_field_deg: 38.4 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle zoom lens with high
zoom ratio". It has 9 elements with spherical surfaces only. The focal length is 1 to 2.36 mm at
f/3.5 to 4.5, with a half field of 38.4 to 17.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 8, at the distance s8 in the table, as printed in the patent.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | s8 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 38.4 | 1.5274 | 1.4826 | 1.490249 |
| 2 | 1.74 | not given | not given | 0.4663 | 0.4215 | 2.098247 |
| 3 | 2.36 | 4.5 | 17.6 | 0.0936 | 0.0488 | 2.602565 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.0189 | 0.1563 | 1.58913 / 61.1 | element 1 |
| 2 | -30.565 | 0.0035 | air |  |
| 3 | 4.7923 | 0.059 | 1.8061 / 40.9 | element 2 |
| 4 | 0.806 | 0.3439 | air |  |
| 5 | -9.3508 | 0.0521 | 1.7865 / 50.2 | element 3 |
| 6 | 2.1211 | 0.0778 | air |  |
| 7 | 1.4414 | 0.158 | 1.7618 / 27.1 | element 4 |
| 8 | 25.5287 | d8 | air |  |
| 9 | 3.3349 | 0.0858 | 1.7725 / 49.6 | element 5 |
| 10 | -6.215 | 0.0035 | air |  |
| 11 | 1.1636 | 0.1691 | 1.5263 / 51.1 | element 6 |
| 12 | 7.3634 | 0.0035 | air |  |
| 13 | 0.6434 | 0.0973 | 1.51823 / 59 | element 7 |
| 14 | 1.1888 | 0.0913 | air |  |
| 15 | 4.9821 | 0.1744 | 1.84666 / 23.9 | element 8 |
| 16 | 0.6116 | 0.1688 | air |  |
| 17 | 3.4938 | 0.132 | 1.54072 / 47.2 | element 9 |
| 18 | -1.2504 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.74 | mm | 0.00696 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 2.36 | mm | 0.00944 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- A second, fixed diaphragm behind the last surface.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
