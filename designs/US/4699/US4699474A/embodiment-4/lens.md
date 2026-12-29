# Zoom lens, 15 elements, 12 to 72 mm, f/1.4

- lens: US4699474A/embodiment-4
- source: US4699474A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12 to 72
- f_number: 1.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 12 to 72 mm at f/1.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.855 behind surface 16, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 12 | 1.4 | not given | 1.236 | 23.637 | 7.423 | 17.581497 |
| 2 | 28.73 | 1.4 | not given | 16.49 | 6.735 | 9.071 | 17.581184 |
| 3 | 72 | 1.4 | not given | 25.895 | 5.216 | 1.185 | 17.580894 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.07 | 2 | 1.80518 / 25.5 | element 1 |
| 2 | 41.84 | 9.9 | 1.58913 / 61.3 | element 2 |
| 3 | -258.048 | 0.2 | air |  |
| 4 | 36.332 | 7.7 | 1.58913 / 61.3 | element 3 |
| 5 | 159.61 | d5 | air |  |
| 6 | 201.972 | 0.95 | 1.755 / 52.3 | element 4 |
| 7 | 16.024 | 4.3 | air |  |
| 8 | -29.861 | 0.8 | 1.6968 / 55.5 | element 5 |
| 9 | 19.232 | 3.3 | 1.80518 / 25.5 | element 6 |
| 10 | 351.175 | d10 | air |  |
| 11 | -19.742 | 0.9 | 1.5168 / 64.2 | element 7 |
| 12 | -164.566 | d12 | air |  |
| 13 | -128.696 | 3.1 | 1.6968 / 55.5 | element 8 |
| 14 | -27.758 | 0.1 | air |  |
| 15 | 88.423 | 2.7 | 1.58913 / 61.3 | element 9 |
| 16 | -205.483 | 3.71 | air |  |
| 17 | 21.235 | 4.6 | 1.5168 / 64.2 | element 10 |
| 18 | -53253.093 | 0.3 | air |  |
| 19 | 46.946 | 2.2 | 1.5168 / 64.2 | element 11 |
| 20 | 122.227 | 1.6 | air |  |
| 21 | -51.893 | 1.05 | 1.80518 / 25.5 | element 12 |
| 22 | 385.111 | 11.1 | air |  |
| 23 | 211.881 | 1.1 | 1.80518 / 25.5 | element 13 |
| 24 | 19.52 | 3.3 | air |  |
| 25 | 44.027 | 2.8 | 1.6968 / 55.5 | element 14 |
| 26 | -28.418 | 0.12 | air |  |
| 27 | 16.457 | 2.4 | 1.6968 / 55.5 | element 15 |
| 28 | 29.254 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 28.73 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the fourth and the fifth lens unit, which is between
  surfaces 16 and 17, without a distance. The middle of the space is taken.
