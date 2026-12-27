# Zoom lens, 6 elements, 1.7 to 1.63 mm, f/7.93 to 7.94

- lens: US8456767B2/example-3
- source: US8456767B2
- example: Example 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1.7 to 1.63
- f_number: 7.93 to 7.94
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Medical Systems Corp. from the patent "Objective optical system". It has 6
elements with spherical surfaces only. The focal length is 1.7 to 1.63 mm at f/7.93 to 7.94. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1.7 | 7.93 | not given | 0.34 | 0.92 | -0.158556 |
| 2 | 1.63 | 7.94 | not given | 0.78 | 0.48 | -0.429615 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.38 | 1.88815 / 40.76 | element 1 |
| 2 | 1.217 | 0.68 | air |  |
| 3 | -10.344 | 0.67 | 1.88815 / 40.76 | element 2 |
| 4 | -18.708 | d4 | air |  |
| 5 | 1.465 | 0.49 | 1.59143 / 61.14 | element 3 |
| 6 | 1.748 | d6 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 4.217 | 1.11 | 1.77621 / 49.6 | element 4 |
| 9 | -4.217 | 0.62 | air |  |
| 10 | infinity | 0.31 | 1.51564 / 75 |  |
| 11 | infinity | 0.62 | air |  |
| 12 | 4.197 | 1.58 | 1.48915 / 70.23 | element 5 |
| 13 | -1.902 | 0.4 | 1.9343 / 18.9 | element 6 |
| 14 | -4.776 | 1.22 | air |  |
| 15 | infinity | 0.4 | 1.52498 / 59.89 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.4 | 1.51825 / 64.14 |  |
| 18 | infinity | 1 | 1.50801 / 60 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 1.63 | mm | 0.00652 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
