# Zoom lens, 14 elements, 1 to 5.6 mm, f/1.2 to 1.75

- lens: US4770510A/example-3
- source: US4770510A
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 5.6
- f_number: 1.2 to 1.75
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 5.6 mm at f/1.2 to 1.75, with a half field of 23.3 degrees.
The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.2 | 23.3 | 0.13663 | 2.08 | 0.3077 | 0.563921 |
| 2 | 5.6 | 1.75 | not given | 2.07658 | 0.33469 | 0.11283 | 0.564975 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.81 | 0.129 | 1.80518 / 25.4 | element 1 |
| 2 | 3.265 | 0.688 | 1.51633 / 64.1 | element 2 |
| 3 | -13.929 | 0.016 | air |  |
| 4 | 2.877 | 0.494 | 1.60311 / 60.7 | element 3 |
| 5 | 16.142 | d5 | air |  |
| 6 | 8.829 | 0.086 | 1.6968 / 55.5 | element 4 |
| 7 | 1.249 | 0.371 | air |  |
| 8 | -1.617 | 0.086 | 1.6968 / 55.5 | element 5 |
| 9 | 1.647 | 0.311 | 1.84666 / 23.9 | element 6 |
| 10 | 19.562 | d10 | air |  |
| 11 | -2.936 | 0.086 | 1.713 / 53.8 | element 7 |
| 12 | -38.498 | d12 | air |  |
| 13 | 21.969 | 0.483 | 1.6968 / 55.5 | element 8 |
| 14 | -2.181 | 0.107 | air |  |
| 15 | infinity | 0.215 | air | stop |
| 16 | 3.638 | 0.376 | 1.63854 / 55.4 | element 9 |
| 17 | -7.639 | 0.178 | air |  |
| 18 | -2.457 | 0.107 | 1.80518 / 25.4 | element 10 |
| 19 | -7.876 | 0.016 | air |  |
| 20 | 2.999 | 0.301 | 1.60311 / 60.7 | element 11 |
| 21 | 18.488 | 1.393 | air |  |
| 22 | 4.95 | 0.086 | 1.80518 / 25.4 | element 12 |
| 23 | 1.791 | 0.132 | air |  |
| 24 | 5.712 | 0.333 | 1.51633 / 64.1 | element 13 |
| 25 | -2.317 | 0.016 | air |  |
| 26 | 2.083 | 0.311 | 1.51633 / 64.1 | element 14 |
| 27 | -12.419 | 0.43 | air |  |
| 28 | infinity | 0.591 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 5.6 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
