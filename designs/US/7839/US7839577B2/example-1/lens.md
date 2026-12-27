# Zoom lens, 17 elements, 18.4 to 102 mm

- lens: US7839577B2/example-1
- source: US7839577B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 102
- f_number: not given
- half_field_deg: 15.1 to 7.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical instrument
incorporating the zoom optical system, and method of manufacturing the zoom optical system". It has
17 elements with spherical surfaces only. The focal length is 18.4 to 102 mm, with a half field of
15.1 to 7.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.4 | not given | not given | 2.299 | 25.861 | 2.226 | 12.882 | 38.531543 |
| 2 | 50 | not given | 15.1 | 24.709 | 9.494 | 6.495 | 8.613 | 54.932904 |
| 3 | 102 | not given | 7.6 | 41.018 | 2.8 | 8.308 | 6.8 | 65.476302 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.7657 | 1.8 | 1.84666 | element 1 |
| 2 | 68.5487 | 6.4 | 1.603112 | element 2 |
| 3 | -1221.9245 | 0.1 | air |  |
| 4 | 58.4567 | 4.4 | 1.696797 | element 3 |
| 5 | 206.7149 | d5 | air |  |
| 6 | 236.8432 | 0.2 | 1.55389 | element 4 |
| 7 | 157.9799 | 1.2 | 1.834807 | element 5 |
| 8 | 14.0568 | 6.046 | air |  |
| 9 | -70.2926 | 1 | 1.834807 | element 6 |
| 10 | 33.518 | 0.55 | air |  |
| 11 | 25.6163 | 5.4 | 1.84666 | element 7 |
| 12 | -45.1693 | 0.457 | air |  |
| 13 | -32.8965 | 1 | 1.834807 | element 8 |
| 14 | -838.1286 | d14 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 28.8113 | 0.8 | 1.85026 | element 9 |
| 17 | 17.553 | 3.8 | 1.49782 | element 10 |
| 18 | -38.2871 | 0.1 | air |  |
| 19 | 31.9433 | 2.8 | 1.719995 | element 11 |
| 20 | -35.1689 | 0.8 | 1.85026 | element 12 |
| 21 | 1996.3119 | d21 | air |  |
| 22 | -56.0395 | 0.8 | 1.729157 | element 13 |
| 23 | 13.0204 | 2.4 | 1.85026 | element 14 |
| 24 | 35.9739 | d24 | air |  |
| 25 | -95.874 | 3.6 | 1.5168 | element 15 |
| 26 | -21.5155 | 0.1 | air |  |
| 27 | 45.7672 | 6.8 | 1.48749 | element 16 |
| 28 | -17.2796 | 1.2 | 1.85026 | element 17 |
| 29 | -59.0941 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.531 | mm | 0.154 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.93 | mm | 0.22 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.472 | mm | 0.262 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
