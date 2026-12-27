# Zoom lens, 17 elements, 18.4 to 102 mm

- lens: US7839577B2/example-4
- source: US7839577B2
- example: Example 4, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 102
- f_number: not given
- half_field_deg: 13.6 to 7.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical instrument
incorporating the zoom optical system, and method of manufacturing the zoom optical system". It has
17 elements with spherical surfaces only. The focal length is 18.4 to 102 mm, with a half field of
13.6 to 7.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.4 | not given | not given | 2.285 | 25.754 | 2.124 | 13.699 | 38.656237 |
| 2 | 56 | not given | 13.6 | 27.419 | 8.221 | 6.971 | 8.852 | 57.578826 |
| 3 | 102 | not given | 7.6 | 41.691 | 2.978 | 8.672 | 7.15 | 65.721132 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.2049 | 1.8 | 1.84666 | element 1 |
| 2 | 69.8832 | 6.4 | 1.60311 | element 2 |
| 3 | -666.6667 | 0.1 | air |  |
| 4 | 61.057 | 4.2 | 1.696797 | element 3 |
| 5 | 194.4178 | d5 | air |  |
| 6 | 119.8559 | 0.2 | 1.55389 | element 4 |
| 7 | 123.4568 | 1.2 | 1.834807 | element 5 |
| 8 | 14.3552 | 5.9 | air |  |
| 9 | -66.8772 | 1 | 1.834807 | element 6 |
| 10 | 30.5641 | 0.8 | air |  |
| 11 | 24.6081 | 5 | 1.84666 | element 7 |
| 12 | -46.9492 | 1 | 1.83481 | element 8 |
| 13 | 105.8367 | d13 | air |  |
| 14 | infinity | 0.4 | air | stop |
| 15 | 28.3977 | 0.9 | 1.79504 | element 9 |
| 16 | 16.3649 | 3.6 | 1.49782 | element 10 |
| 17 | -62.6784 | 0.1 | air |  |
| 18 | 35 | 2.8 | 1.7725 | element 11 |
| 19 | -35 | 0.8 | 1.85026 | element 12 |
| 20 | -200 | d20 | air |  |
| 21 | -58.5686 | 0.8 | 1.729157 | element 13 |
| 22 | 12.6629 | 2.4 | 1.85026 | element 14 |
| 23 | 34.2136 | d23 | air |  |
| 24 | -243.8316 | 3.4 | 1.48749 | element 15 |
| 25 | -23.345 | 0.1 | air |  |
| 26 | 51.7327 | 6.8 | 1.48749 | element 16 |
| 27 | -17.3098 | 1.2 | 1.85026 | element 17 |
| 28 | -53.1334 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.655 | mm | 0.155 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 56 | mm | 0.224 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.579 | mm | 0.23 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.718 | mm | 0.263 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
