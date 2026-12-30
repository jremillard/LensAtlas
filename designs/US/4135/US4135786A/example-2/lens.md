# Zoom lens, 19 elements, 5.7 to 85 mm, f/1.4 to 1.8

- lens: US4135786A/example-2
- source: US4135786A
- example: Example 2 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.7 to 85
- f_number: 1.4 to 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 19 elements with
spherical surfaces only. The focal length is 5.7 to 85 mm at f/1.4 to 1.8. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 21. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d13 | d15 | d20 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 5.7 | 1.4 | 0.7989 | 23.1365 | 45.0842 | 1.9327 | 7.582777 |
| 2 | 30 | not given | 27.9989 | 6.9565 | 21.9434 | 14.0536 | 7.582837 |
| 3 | 85 | 1.8 | 35.8589 | 5.8565 | 2.9094 | 26.3275 | 7.583236 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -371.167 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 94.316 | 1.44 | air |  |
| 3 | 134.619 | 7.25 | 1.60311 / 60.7 | element 2 |
| 4 | -203.77 | 0.15 | air |  |
| 5 | 76.372 | 8.33 | 1.60311 / 60.7 | element 3 |
| 6 | -307.891 | 0.15 | air |  |
| 7 | 51.609 | 5.72 | 1.6968 / 55.5 | element 4 |
| 8 | 118.997 | d8 | air |  |
| 9 | 82.49 | 1 | 1.804 / 46.6 | element 5 |
| 10 | 16.416 | 6.8 | air |  |
| 11 | -33.441 | 0.8 | 1.804 / 46.6 | element 6 |
| 12 | 20.124 | 4.4 | 1.92286 / 21.3 | element 7 |
| 13 | 262.115 | d13 | air |  |
| 14 | -23.309 | 2.34 | 1.60311 / 60.7 | element 8 |
| 15 | -31.24 | d15 | air |  |
| 16 | -211.031 | 4.77 | 1.6968 / 55.5 | element 9 |
| 17 | -38.698 | 0.15 | air |  |
| 18 | 47.444 | 7.76 | 1.6516 / 58.6 | element 10 |
| 19 | -28.376 | 0.8 | 1.80518 / 25.4 | element 11 |
| 20 | -74.181 | d20 | air |  |
| 21 | -28.508 | 1 | 1.60311 / 60.7 | element 12 |
| 22 | 126.668 | 1.5 | air |  |
| 23 | infinity | 11 | 1.63854 / 55.5 | element 13 |
| 24 | infinity | 5.5 | air |  |
| 25 | 49.837 | 3 | 1.8061 / 40.9 | element 14 |
| 26 | -53.168 | 0.15 | air |  |
| 27 | 12.6686 | 4.3 | 1.6516 / 58.6 | element 15 |
| 28 | 67.666 | 1.93 | air |  |
| 29 | 120.165 | 0.7 | 1.80518 / 25.4 | element 16 |
| 30 | 8.6197 | 2.75 | air |  |
| 31 | infinity | 10.5 | 1.63854 / 55.4 | element 17 |
| 32 | infinity | 0.2 | air |  |
| 33 | 14.781 | 0.8 | 1.7552 / 27.5 | element 18 |
| 34 | 10.1994 | 2.5 | 1.58913 / 61.1 | element 19 |
| 35 | -56.1392 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.7 | mm | 1.7 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 1.7 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 85 | mm | 1.7 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image stays at the same distance (7.58) at all three positions, which shows that the table is
  intact. The printed focal lengths are rounded; the table gives 5.85, 30.26 and 83.42.
- The patent places the diaphragm between surfaces 20 and 21, in a moving space, without its
  distance.
- Surfaces 23 and 24 are a glass block, probably the beam splitter of the finder.
- The index of element 16 is printed as 0.80518. Used: 1.80518, as in example 1.
- The radii of surfaces 31 and 32 are printed as "0.", which means flat: a glass block.
- The table was read by an AI from the text of the patent and traced before it was taken.
