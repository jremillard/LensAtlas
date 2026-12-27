# Zoom lens, 9 elements, 3.538 to 10.193 mm

- lens: USRE39899E/example-5
- source: USRE39899E
- example: Example 5, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.538 to 10.193
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 9 elements with
spherical surfaces only. The focal length is 3.538 to 10.193 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.538 | not given | not given | 0.49 | 5.6 | 3.2 | 1.45 | 3.521262 |
| 2 | 6.063 | not given | not given | 3.25 | 2.83 | 2.06 | 1.97 | 4.135785 |
| 3 | 10.193 | not given | not given | 5.27 | 0.84 | 0.6 | 2.55 | 5.018688 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.7 | 0.75 | 1.80518 / 25.42 | element 1 |
| 2 | 8.376 | 0.22 | air |  |
| 3 | 8.983 | 3.12 | 1.6968 / 55.53 | element 2 |
| 4 | 1994.627 | d4 | air |  |
| 5 | 272.962 | 0.51 | 1.7725 / 49.6 | element 3 |
| 6 | 3.607 | 1.9 | air |  |
| 7 | -67.501 | 0.51 | 1.48749 / 70.23 | element 4 |
| 8 | 6.854 | 1.49 | 1.7225 / 29.2 | element 5 |
| 9 | 47.648 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 5.926 | 1.93 | 1.6691 / 55.4 | element 6 |
| 12 | -19.572 | 0.09 | air |  |
| 13 | 4.844 | 1.64 | 1.6779 / 55.34 | element 7 |
| 14 | 51.623 | 0.45 | 1.84666 / 23.78 | element 8 |
| 15 | 3.195 | d15 | air |  |
| 16 | 6.105 | 1.82 | 1.6691 / 55.4 | element 9 |
| 17 | -24.73 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.538 | mm | 0.0142 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 6.063 | mm | 0.0243 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 10.193 | mm | 0.0408 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
