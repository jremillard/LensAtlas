# Zoom lens, 11 elements, 4.7 to 13.63 mm, f/2.8 to 4.6

- lens: US7408583B2/example-6
- source: US7408583B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 13.63
- f_number: 2.8 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Camera, Inc. from the patent "Taking lens apparatus". It has 11
elements with spherical surfaces only. The focal length is 4.7 to 13.63 mm at f/2.8 to 4.6. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 2.8 | not given | 1 | 13.974 | 0.5 | 1.143 |
| 2 | 8.93 | 3.6 | not given | 1.55 | 4.376 | 5.073 | 5.618 |
| 3 | 13.63 | 4.6 | not given | 1 | 0.945 | 2.603 | 12.069 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.317 | 0.9 | 1.85 / 40.04 | element 1 |
| 2 | 9.248 | 2.5 | air |  |
| 3 | infinity | 9.5 | air |  |
| 4 | infinity | d4 | air |  |
| 5 | 89.104 | 1.1 | 1.522 / 52.2 | element 2 |
| 6 | 7.292 | 1.09 | air |  |
| 7 | 8.688 | 1.5 | 1.80518 / 25.43 | element 3 |
| 8 | 17.828 | d8 | air |  |
| 9 | 57.157 | 2.152 | 1.6935 / 50.29 | element 4 |
| 10 | -8.089 | 0.01 | 1.514 / 42.83 | element 5 |
| 11 | -8.089 | 0.8 | 1.84666 / 23.82 | element 6 |
| 12 | -15.704 | d12 | air | stop |
| 13 | infinity | 1.007 | air |  |
| 14 | 6.736 | 6.2 | 1.7545 / 32.83 | element 7 |
| 15 | -5.747 | 0.01 | 1.514 / 42.83 | element 8 |
| 16 | -5.747 | 1.058 | 1.84666 / 23.82 | element 9 |
| 17 | 3.969 | 1 | air |  |
| 18 | 5.495 | 1.3 | 1.522 / 52.2 | element 10 |
| 19 | 9.536 | d19 | air |  |
| 20 | -20.361 | 2 | 1.522 / 52.2 | element 11 |
| 21 | -5.452 | 0.6 | air |  |
| 22 | infinity | 1.667 | 1.5168 / 64.2 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 8.93 | mm | 0.0357 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 13.63 | mm | 0.0545 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
