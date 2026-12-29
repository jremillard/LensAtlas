# Zoom lens, 14 elements, 1 to 3.797 mm, f/1.6

- lens: US4525036A/example-6
- source: US4525036A
- example: Example 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.797
- f_number: 1.6
- half_field_deg: 23 to 6.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tokyo Shibaura Denki Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements
with spherical surfaces only. The focal length is 1 to 3.797 mm at f/1.6, with a half field of 23 to
6.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 23 | 0.13 | 1.627 | 0.213 | 0.428592 |
| 2 | 2.149 | 1.6 | not given | 1.095 | 0.47 | 0.086 | 0.844352 |
| 3 | 3.797 | 1.6 | 6.5 | 1.59 | 0.165 | 0.216 | 0.426052 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.115 | 0.15 | 1.80518 / 25.4 | element 1 |
| 2 | 2.568 | 0.61 | 1.58913 / 61 | element 2 |
| 3 | -6.924 | 0.01 | air |  |
| 4 | 2.083 | 0.25 | 1.58913 / 61 | element 3 |
| 5 | 3.418 | d5 | air |  |
| 6 | 88.383 | 0.08 | 1.7725 / 49.6 | element 4 |
| 7 | 1.405 | 0.22 | air |  |
| 8 | -1.621 | 0.08 | 1.7725 / 49.6 | element 5 |
| 9 | 1.3 | 0.23 | 1.84666 / 23.9 | element 6 |
| 10 | -46.805 | d10 | air |  |
| 11 | -2.534 | 0.08 | 1.6968 / 55.5 | element 7 |
| 12 | 3687.097 | d12 | air |  |
| 13 | infinity | 0.1 | air | stop |
| 14 | 8.084 | 0.27 | 1.6968 / 55.5 | element 8 |
| 15 | -1.935 | 0.07 | air |  |
| 16 | 2.173 | 0.25 | 1.6968 / 55.5 | element 9 |
| 17 | -7.824 | 0.1 | air |  |
| 18 | -2.042 | 0.09 | 1.84666 / 23.9 | element 10 |
| 19 | -19.819 | 0.01 | air |  |
| 20 | 1.622 | 0.34 | 1.60311 / 60.7 | element 11 |
| 21 | -4.974 | 0.72 | air |  |
| 22 | -3.555 | 0.08 | 1.834 / 37.2 | element 12 |
| 23 | 0.897 | 0.2 | air |  |
| 24 | 5.416 | 0.22 | 1.51633 / 64.1 | element 13 |
| 25 | -1.726 | 0.01 | air |  |
| 26 | 1.167 | 0.41 | 1.51633 / 64.1 | element 14 |
| 27 | -2.565 | 0.08 | air |  |
| 28 | infinity | 0.47 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.429 | mm | 0.00172 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 2.149 | mm | 0.0086 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.429 | mm | 0.00172 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 3.797 | mm | 0.0152 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.429 | mm | 0.00172 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Exit pupil 39.445 in front of the image plane.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 2.58824),
  `bf_2` (calculated 0.844352), `bf_3` (calculated 0.426052). Position 2 has a misprint in d12,
  0.086: with 0.406 the lens gives the printed focal length and back focus, and the spaces have the
  same sum as at the ends.
