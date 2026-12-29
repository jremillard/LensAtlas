# Zoom lens, 13 elements, 1 to 5.7 mm, f/2

- lens: US5056900A/example-2
- source: US5056900A
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 2
- half_field_deg: 24 to 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 1 to 5.7 mm at f/2, with a half field of 24 to 4.5 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 24 | 0.17 | 2.54 | 0.14 | 0.754189 |
| 2 | 2.85 | 2 | not given | 1.75 | 0.58 | 0.52 | 0.751697 |
| 3 | 5.7 | 2 | 4.5 | 2.37 | 0.28 | 0.2 | 0.757118 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.212 | 0.159 | 1.80518 / 25.4 | element 1 |
| 2 | 3.732 | 0.722 | 1.51633 / 64.1 | element 2 |
| 3 | -8.793 | 0.027 | air |  |
| 4 | 2.935 | 0.43 | 1.62299 / 58.1 | element 3 |
| 5 | 9.844 | d5 | air |  |
| 6 | 11.124 | 0.111 | 1.6968 / 55.5 | element 4 |
| 7 | 1.186 | 0.339 | air |  |
| 8 | -1.621 | 0.111 | 1.6968 / 55.5 | element 5 |
| 9 | 1.622 | 0.305 | 1.84666 / 23.8 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | -2.618 | 0.111 | 1.6968 / 55.5 | element 7 |
| 12 | -18.819 | d12 | air |  |
| 13 | 6.635 | 0.305 | 1.65844 / 50.9 | element 8 |
| 14 | -2.685 | 0.458 | air |  |
| 15 | infinity | 0.25 | air | stop |
| 16 | 2.86 | 0.333 | 1.71999 / 50.3 | element 9 |
| 17 | -10.778 | 0.136 | air |  |
| 18 | -1.95 | 0.111 | 1.80518 / 25.4 | element 10 |
| 19 | infinity | 0.139 | air |  |
| 20 | 3.6 | 0.347 | 1.67003 / 47.3 | element 11 |
| 21 | -3.6 | 0.746 | air |  |
| 22 | 1.688 | 0.111 | 1.80518 / 25.4 | element 12 |
| 23 | 1.13 | 0.103 | air |  |
| 24 | 2.159 | 0.319 | 1.51633 / 64.1 | element 13 |
| 25 | -3.907 | 0.75 | air |  |
| 26 | infinity | 0.639 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 2.85 | mm | 0.0114 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
