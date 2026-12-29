# Zoom lens, 13 elements, 1 to 5.7 mm, f/2

- lens: US5056900A/example-3
- source: US5056900A
- example: Example 3, in text.md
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
| 1 | 1 | 2 | 24 | 0.17 | 2.56 | 0.14 | 0.942712 |
| 2 | 2.85 | 2 | not given | 1.75 | 0.59 | 0.52 | 0.946896 |
| 3 | 5.7 | 2 | 4.5 | 2.38 | 0.28 | 0.22 | 0.93094 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.591 | 0.159 | 1.80518 / 25.4 | element 1 |
| 2 | 3.783 | 0.736 | 1.51633 / 64.1 | element 2 |
| 3 | -8.67 | 0.027 | air |  |
| 4 | 2.936 | 0.43 | 1.63854 / 55.4 | element 3 |
| 5 | 9.488 | d5 | air |  |
| 6 | 10.577 | 0.111 | 1.6968 / 55.5 | element 4 |
| 7 | 1.171 | 0.34 | air |  |
| 8 | -1.617 | 0.111 | 1.6968 / 55.5 | element 5 |
| 9 | 1.617 | 0.333 | 1.84666 / 23.8 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | -2.993 | 0.111 | 1.7725 / 49.6 | element 7 |
| 12 | -26.653 | d12 | air |  |
| 13 | 7.393 | 0.277 | 1.67003 / 47.3 | element 8 |
| 14 | -2.989 | 0.458 | air |  |
| 15 | infinity | 0.347 | air | stop |
| 16 | 3.734 | 0.333 | 1.71999 / 50.3 | element 9 |
| 17 | -4.903 | 0.116 | air |  |
| 18 | -2.02 | 0.111 | 1.80518 / 25.4 | element 10 |
| 19 | 1884.711 | 0.138 | air |  |
| 20 | 3.807 | 0.338 | 1.63854 / 55.4 | element 11 |
| 21 | -3.807 | 0.964 | air |  |
| 22 | 2.026 | 0.111 | 1.80518 / 25.4 | element 12 |
| 23 | 1.307 | 0.083 | air |  |
| 24 | 2.525 | 0.333 | 1.62374 / 47.1 | element 13 |
| 25 | -4.651 | 0.555 | air |  |
| 26 | infinity | 0.833 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 2.85 | mm | 0.0114 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
