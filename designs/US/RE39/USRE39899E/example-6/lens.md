# Zoom lens, 8 elements, 2.478 to 7.162 mm

- lens: USRE39899E/example-6
- source: USRE39899E
- example: Example 6, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.478 to 7.162
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 8 elements with
spherical surfaces only. The focal length is 2.478 to 7.162 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.478 | not given | not given | 0.38 | 6.07 | 3.25 | 1.3 | 2.826414 |
| 2 | 4.226 | not given | not given | 3.62 | 2.83 | 2.05 | 1.88 | 3.429516 |
| 3 | 7.162 | not given | not given | 5.92 | 0.56 | 0.56 | 2.14 | 4.651508 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.758 | 1.55 | 1.48749 / 70.23 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 8.156 | 0.47 | 1.84666 / 23.78 | element 2 |
| 4 | 3.02 | 2.04 | air |  |
| 5 | -10.317 | 0.38 | 1.48749 / 70.23 | element 3 |
| 6 | 3.905 | 1.69 | 1.84666 / 23.78 | element 4 |
| 7 | 15.206 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 6.594 | 1.28 | 1.58913 / 61.3 | element 5 |
| 10 | -13.376 | 0.08 | air |  |
| 11 | 3.521 | 1.63 | 1.7725 / 49.6 | element 6 |
| 12 | 32.979 | 0.34 | 1.84666 / 23.78 | element 7 |
| 13 | 2.478 | d13 | air |  |
| 14 | 5.082 | 1.23 | 1.58913 / 61.3 | element 8 |
| 15 | -11.553 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.478 | mm | 0.00991 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 4.226 | mm | 0.0169 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 7.162 | mm | 0.0286 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
