# Zoom lens, 13 elements, 8.711 to 24.779 mm, f/1 to 2.5

- lens: US4506970A/example-2
- source: US4506970A
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.711 to 24.779
- f_number: 1 to 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Focus detection device". It has 13 elements
with spherical surfaces only. The focal length is 8.711 to 24.779 mm at f/1 to 2.5. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 8.711 | 1 | not given | 1.296 | 14.343 | 4.35 | 7.945954 |
| 2 | 14.682 | 2 | not given | 9.511 | 9.478 | 1 | 7.94685 |
| 3 | 24.779 | 2.5 | not given | 14.394 | 1.245 | 4.35 | 7.949707 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.03 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 37.25 | 7.52 | 1.58913 / 61 | element 2 |
| 3 | -76.41 | 0.12 | air |  |
| 4 | 25.08 | 4.51 | 1.62299 / 58.2 | element 3 |
| 5 | 67.9 | d5 | air |  |
| 6 | -953.36 | 0.9 | 1.58913 / 61 | element 4 |
| 7 | 11.47 | 3.24 | air |  |
| 8 | -19.41 | 0.72 | 1.58913 / 61 | element 5 |
| 9 | 14.17 | 2.69 | 1.80518 / 25.4 | element 6 |
| 10 | 72.77 | d10 | air |  |
| 11 | 27.54 | 2.68 | 1.58913 / 61 | element 7 |
| 12 | -107.51 | d12 | air |  |
| 13 | infinity | 7 | 1.51633 / 64.1 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 2.5 | air | stop |
| 16 | 33.89 | 2.24 | 1.7725 / 49.6 | element 8 |
| 17 | -8678.08 | 0.1 | air |  |
| 18 | 21.22 | 2.65 | 1.7725 / 49.6 | element 9 |
| 19 | -317.31 | 1.13 | air |  |
| 20 | -17.76 | 5.03 | 1.80518 / 25.4 | element 10 |
| 21 | 17.05 | 3.86 | air |  |
| 22 | 84.74 | 5.22 | 1.7725 / 49.6 | element 11 |
| 23 | -15.36 | 0.07 | air |  |
| 24 | 14.31 | 4.68 | 1.7725 / 49.6 | element 12 |
| 25 | -21.14 | 0.6 | 1.80518 / 25.4 | element 13 |
| 26 | 67.66 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.711 | mm | 0.0348 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.95 | mm | 0.0318 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.682 | mm | 0.0587 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.95 | mm | 0.0318 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 24.779 | mm | 0.0991 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.95 | mm | 0.0318 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
