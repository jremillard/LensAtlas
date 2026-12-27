# Zoom lens, 14 elements, 82.4 to 156 mm, f/4.6

- lens: US9213173B2/table-4
- source: US9213173B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.4 to 156
- f_number: 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 82.4 to 156 mm at f/4.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 82.4 | 4.6 | not given | 63.11 | 4.98 | 37.8 | 101.70656 |
| 2 | 105 | 4.6 | not given | 36.52 | 11.73 | 31.04 | 108.472493 |
| 3 | 156 | 4.6 | not given | 7.05 | 25.98 | 16.8 | 122.706154 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.753 | 2.5 | 1.72916 / 54.7 | element 1 |
| 2 | 45.01 | 10 | air |  |
| 3 | -405.844 | 2.5 | 1.62041 / 60.3 | element 2 |
| 4 | 138.488 | 1.59 | air |  |
| 5 | 60.732 | 5.88 | 1.80518 / 25.4 | element 3 |
| 6 | 96.533 | d6 | air |  |
| 7 | 229.041 | 6.2 | 1.804 / 46.6 | element 4 |
| 8 | -65.056 | 2 | 1.80518 / 25.5 | element 5 |
| 9 | -200.941 | 0.1 | air |  |
| 10 | 67.27 | 4.5 | 1.72916 / 54.7 | element 6 |
| 11 | 184.148 | 0.32 | air |  |
| 12 | 111.019 | 2 | 1.51742 / 52.4 | element 7 |
| 13 | 22.407 | 11.3 | 1.497 / 81.6 | element 8 |
| 14 | 108.055 | d14 | air |  |
| 15 | infinity | 2.4 | air | stop |
| 16 | -81.228 | 4.4 | 1.8044 / 39.6 | element 9 |
| 17 | -39.629 | 2 | 1.60311 / 60.7 | element 10 |
| 18 | 52.451 | 1.5 | air |  |
| 19 | 49 | 4 | 1.78472 / 25.7 | element 11 |
| 20 | 60.648 | d20 | air |  |
| 21 | -217.12 | 4.7 | 1.497 / 81.6 | element 12 |
| 22 | -54.83 | 0.1 | air |  |
| 23 | 78.887 | 6.56 | 1.48749 / 70.2 | element 13 |
| 24 | -59.564 | 0.22 | air |  |
| 25 | -58.995 | 2 | 1.8044 / 39.6 | element 14 |
| 26 | -298.804 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.4 | mm | 0.33 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 101.71 | mm | 0.407 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 108.46 | mm | 0.434 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 156 | mm | 0.624 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 122.71 | mm | 0.491 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
