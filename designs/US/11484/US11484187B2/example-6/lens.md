# Zoom lens, 9 elements, 0.95 to 1.03 mm, f/5.51 to 5.75

- lens: US11484187B2/example-6
- source: US11484187B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 0.95 to 1.03
- f_number: 5.51 to 5.75
- half_field_deg: 82.35
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system". It has 9
elements with spherical surfaces only. The focal length is 0.95 to 1.03 mm at f/5.51 to 5.75, with a
half field of 82.35 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 | d23 |
|---|---|---|---|---|---|---|
| 1 | 0.95 | 5.51 | not given | 0.26 | 0.62 | -0.057896 |
| 2 | 1.03 | 5.75 | 82.35 | 0.565 | 0.315 | -0.304527 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.77066 / 71.8 | element 1 |
| 2 | 0.703 | 0.43 | air |  |
| 3 | infinity | 0.3 | 1.523 / 65.1 |  |
| 4 | infinity | 0.152 | air |  |
| 5 | -2.439 | 0.3 | 2.01169 / 28.1 | element 2 |
| 6 | infinity | 0.45 | 1.73234 / 54.7 | element 3 |
| 7 | -1.5821 | 0.03 | air |  |
| 8 | 3.175 | 0.73 | 1.82017 / 46.4 | element 4 |
| 9 | -2.4256 | d9 | air |  |
| 10 | -4.6121 | 0.31 | 2.01169 / 28.1 | element 5 |
| 11 | infinity | 0 | air |  |
| 12 | infinity | 0.02 | air | stop |
| 13 | 2.4154 | 0.72 | 1.9343 / 18.7 | element 6 |
| 14 | 1.1456 | d14 | air |  |
| 15 | 2.7365 | 0.48 | 1.88815 / 40.5 | element 7 |
| 16 | -77.2763 | 0.08 | air |  |
| 17 | 1.6566 | 0.94 | 1.73234 / 54.5 | element 8 |
| 18 | -1.5656 | 0.3 | 2.01169 / 28.1 | element 9 |
| 19 | -1469.9702 | 0.41 | air |  |
| 20 | infinity | 0.4 | 1.51825 / 64.1 |  |
| 21 | infinity | 0.02 | 1.515 / 64 |  |
| 22 | infinity | 0.5 | 1.6135 / 50.5 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.95 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 1.03 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
