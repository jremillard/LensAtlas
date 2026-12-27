# Zoom lens, 18 elements, 18.4 to 102 mm

- lens: US7839577B2/example-3
- source: US7839577B2
- example: Example 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 102
- f_number: not given
- half_field_deg: 12.9 to 7.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical instrument
incorporating the zoom optical system, and method of manufacturing the zoom optical system". It has
18 elements with spherical surfaces only. The focal length is 18.4 to 102 mm, with a half field of
12.9 to 7.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d24 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.4 | not given | not given | 2.247 | 25.134 | 2.2 | 13.333 | 38.694753 |
| 2 | 59.7 | not given | 12.9 | 29.146 | 7.465 | 7.569 | 7.965 | 60.377597 |
| 3 | 102 | not given | 7.6 | 42.037 | 3 | 9.131 | 6.402 | 68.475675 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.4724 | 1.8 | 1.84666 | element 1 |
| 2 | 69.1021 | 6.4 | 1.603112 | element 2 |
| 3 | -2729.7997 | 0.1 | air |  |
| 4 | 59.5124 | 4.4 | 1.696797 | element 3 |
| 5 | 188.2713 | d5 | air |  |
| 6 | 149.1403 | 0.2 | 1.55389 | element 4 |
| 7 | 114.4734 | 1.2 | 1.834807 | element 5 |
| 8 | 13.7192 | 6.052 | air |  |
| 9 | -83.2727 | 1 | 1.834807 | element 6 |
| 10 | 27.0187 | 0.3 | air |  |
| 11 | 22.4091 | 5.4 | 1.84666 | element 7 |
| 12 | -51.6011 | 0.473 | air |  |
| 13 | -35.9379 | 1 | 1.834807 | element 8 |
| 14 | -5104.6562 | d14 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 24.8451 | 0.8 | 1.85026 | element 9 |
| 17 | 15.3912 | 3.5 | 1.49782 | element 10 |
| 18 | -60.7317 | 0.2 | air |  |
| 19 | 32.4917 | 2.6 | 1.618 | element 11 |
| 20 | -66.3858 | 0.8 | 1.805181 | element 12 |
| 21 | -199.4854 | d21 | air |  |
| 22 | -69.6506 | 1 | 1.754999 | element 13 |
| 23 | 13.7176 | 2.4 | 1.85026 | element 14 |
| 24 | 41.6184 | d24 | air |  |
| 25 | -25.6503 | 2 | 1.60342 | element 15 |
| 26 | -19.038 | 0.2 | air |  |
| 27 | 116.5539 | 2.2 | 1.58913 | element 16 |
| 28 | -111.2899 | 0.2 | air |  |
| 29 | 47.3238 | 6.2 | 1.49782 | element 17 |
| 30 | -18.8328 | 1.2 | 1.85026 | element 18 |
| 31 | -75.3645 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.694 | mm | 0.155 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 59.7 | mm | 0.239 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.376 | mm | 0.242 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.475 | mm | 0.274 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
