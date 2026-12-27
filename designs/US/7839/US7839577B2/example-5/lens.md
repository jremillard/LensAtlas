# Zoom lens, 16 elements, 18.4 to 102 mm

- lens: US7839577B2/example-5
- source: US7839577B2
- example: Example 5, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 102
- f_number: not given
- half_field_deg: 13.2 to 7.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical instrument
incorporating the zoom optical system, and method of manufacturing the zoom optical system". It has
16 elements with spherical surfaces only. The focal length is 18.4 to 102 mm, with a half field of
13.2 to 7.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.4 | not given | not given | 1.925 | 24.941 | 2.033 | 13.813 | 38.310327 |
| 2 | 57.4 | not given | 13.2 | 27.504 | 7.881 | 7.048 | 8.798 | 58.030746 |
| 3 | 102 | not given | 7.6 | 41.483 | 3.243 | 8.771 | 7.075 | 65.483106 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.0748 | 1.8 | 1.80518 | element 1 |
| 2 | 58.263 | 6.65 | 1.60311 | element 2 |
| 3 | 1138.2722 | 0.1 | air |  |
| 4 | 63.1334 | 4.4 | 1.6968 | element 3 |
| 5 | 263.2418 | d5 | air |  |
| 6 | 161.2961 | 0.2 | 1.55389 | element 4 |
| 7 | 135.3684 | 1.2 | 1.8061 | element 5 |
| 8 | 14.0958 | 6.05 | air |  |
| 9 | -74.9323 | 1 | 1.8061 | element 6 |
| 10 | 28.3988 | 0.85 | air |  |
| 11 | 23.8014 | 5.5 | 1.84666 | element 7 |
| 12 | -38.653 | 0.2 | air |  |
| 13 | -33.8807 | 1 | 1.8061 | element 8 |
| 14 | 94.5733 | d14 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 31.0087 | 1.2 | 1.7552 | element 9 |
| 17 | 15.8999 | 4.4 | 1.49782 | element 10 |
| 18 | -53.0423 | 0.1 | air |  |
| 19 | 28.4992 | 2.5 | 1.618 | element 11 |
| 20 | -146.7709 | d20 | air |  |
| 21 | -57.7504 | 0.8 | 1.72916 | element 12 |
| 22 | 13.04 | 2.4 | 1.85026 | element 13 |
| 23 | 35.6734 | d23 | air |  |
| 24 | -262.4339 | 3.5 | 1.5168 | element 14 |
| 25 | -22.7054 | 0.4 | air |  |
| 26 | 51.9563 | 6.7 | 1.48749 | element 15 |
| 27 | -16.7199 | 1.2 | 1.85026 | element 16 |
| 28 | -68.5435 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.31 | mm | 0.153 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 57.4 | mm | 0.23 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.032 | mm | 0.232 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.481 | mm | 0.262 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
