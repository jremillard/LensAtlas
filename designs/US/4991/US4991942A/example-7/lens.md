# Zoom lens, 10 elements, 7.54 to 25.81 mm, f/2.5 to 3.3

- lens: US4991942A/example-7
- source: US4991942A
- example: Example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.54 to 25.81
- f_number: 2.5 to 3.3
- half_field_deg: 27.95 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 7.54 to 25.81 mm at f/2.5 to 3.3, with a half field of 27.95 to
8.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.54 | 2.5 | 27.95 | 1.25 | 13.6 | 6.67 | 2.4 | 3.44811 |
| 2 | 16.94 | not given | not given | 9.15 | 5.7 | 4.1 | 4.97 | 3.446613 |
| 3 | 25.81 | 3.3 | 8.8 | 12.54 | 2.31 | 2.83 | 6.24 | 3.446622 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.798 | 1.3 | 1.80518 / 25.4 | element 1 |
| 2 | 38.819 | 4 | 1.51633 / 64.1 | element 2 |
| 3 | -109.888 | 0.15 | air |  |
| 4 | 22.278 | 2.9 | 1.6968 / 55.5 | element 3 |
| 5 | 92.355 | d5 | air |  |
| 6 | -1280.024 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 7.38 | 1.95 | air |  |
| 8 | 150.139 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 11.845 | 1.07 | air |  |
| 10 | 11.195 | 1.8 | 1.84666 / 23.9 | element 6 |
| 11 | 41.289 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 37.119 | 2.5 | 1.56732 / 42.8 | element 7 |
| 14 | -18.317 | 0.15 | air |  |
| 15 | 9.227 | 2.5 | 1.7725 / 49.6 | element 8 |
| 16 | -181.158 | 0.22 | air |  |
| 17 | -38.723 | 4.8 | 1.84666 / 23.9 | element 9 |
| 18 | 6.77 | 0.81 | air |  |
| 19 | 21.487 | 2.4 | 1.62299 / 58.1 | element 10 |
| 20 | -16.865 | d20 | air |  |
| 21 | infinity | 6.45 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.54 | mm | 0.0302 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.45 | mm | 0.0138 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 16.94 | mm | 0.0678 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.45 | mm | 0.0138 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 25.81 | mm | 0.103 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.45 | mm | 0.0138 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
