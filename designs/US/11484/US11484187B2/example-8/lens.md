# Zoom lens, 9 elements, 1.01 to 1.07 mm, f/5.66 to 5.74

- lens: US11484187B2/example-8
- source: US11484187B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1.01 to 1.07
- f_number: 5.66 to 5.74
- half_field_deg: 39.7
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system". It has 9
elements with spherical surfaces only. The focal length is 1.01 to 1.07 mm at f/5.66 to 5.74, with a
half field of 39.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d23 |
|---|---|---|---|---|---|---|
| 1 | 1.01 | 5.66 | not given | 0.26 | 0.62 | -0.090136 |
| 2 | 1.07 | 5.74 | 39.7 | 0.6 | 0.284 | -0.355244 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.77066 / 71.8 | element 1 |
| 2 | 0.7265 | 0.51 | air |  |
| 3 | infinity | 0.3 | 1.523 / 65.1 |  |
| 4 | infinity | 0.11 | air |  |
| 5 | -2.1754 | 0.52 | 1.51825 / 63.9 | element 2 |
| 6 | -1.5852 | 0.08 | air |  |
| 7 | 2.6313 | 0.77 | 1.82017 / 46.4 | element 3 |
| 8 | -2.4479 | d8 | air |  |
| 9 | -6.3004 | 0.31 | 2.01169 / 28.1 | element 4 |
| 10 | -11.9369 | 0.02 | air |  |
| 11 | infinity | 0 | air | stop |
| 12 | 14.9442 | 0.4 | 2.01169 / 28.1 | element 5 |
| 13 | -2.3569 | 0.3 | 1.85504 / 23.6 | element 6 |
| 14 | 1.5468 | d14 | air |  |
| 15 | 6.7294 | 0.48 | 1.88815 / 40.5 | element 7 |
| 16 | -8.405 | 0.08 | air |  |
| 17 | 1.5307 | 0.93 | 1.73234 / 54.5 | element 8 |
| 18 | -2.1409 | 0.3 | 2.01169 / 28.1 | element 9 |
| 19 | 11.0751 | 0.45 | air |  |
| 20 | infinity | 0.4 | 1.51825 / 64.1 |  |
| 21 | infinity | 0.02 | 1.515 / 64 |  |
| 22 | infinity | 0.5 | 1.6135 / 50.5 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.01 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 1.07 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
