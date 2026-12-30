# Telephoto lens, 10 elements, 200 mm, f/4

- lens: US4666260A/example-3
- source: US4666260A
- example: Example 3, in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 200
- f_number: 4
- half_field_deg: 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto macro lens
system". It has 10 elements with spherical surfaces only. The focal length is 200 mm at f/4, with a
half field of 6.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | d8 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 200 | 4 | 6.2 | infinity | 10.17 | 7.41 | 79.538834 |
| 2 | not given | not given | not given | 301.8 | 12.5 | 59.15 | 75.703601 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.721 | 5 | 1.48749 / 70.1 | element 1 |
| 2 | 272.535 | 0.5 | air |  |
| 3 | 55.467 | 9.73 | 1.497 / 81.6 | element 2 |
| 4 | -2363.353 | 0.5 | air |  |
| 5 | 42.491 | 7.07 | 1.497 / 81.6 | element 3 |
| 6 | 94.39 | 2.96 | air |  |
| 7 | 180.755 | 2.8 | 1.6134 / 43.8 | element 4 |
| 8 | 30.633 | d8 | air |  |
| 9 | -60.559 | 2.5 | 1.63636 / 35.4 | element 5 |
| 10 | -401.868 | 3.71 | 1.6968 / 55.5 | element 6 |
| 11 | -89.719 | 0.2 | air |  |
| 12 | 141.85 | 3.8 | 1.7725 / 49.7 | element 7 |
| 13 | -428.544 | d13 | air |  |
| 14 | -207.666 | 2.79 | 1.80518 / 25.4 | element 8 |
| 15 | -69.894 | 0.1 | air |  |
| 16 | -83.678 | 5.5 | 1.7725 / 49.7 | element 9 |
| 17 | 52.083 | 39.67 | air |  |
| 18 | 87.211 | 5 | 1.51633 / 64.1 | element 10 |
| 19 | -285.41 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 79.4 | mm | 0.318 | printed | lens table of Example 3 in text.md |
| image_2 | paraxial image behind the last surface of the table | position 2 | 75.5 | mm | 0.302 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A third setting between the two is printed (d8 = 11.58, d13 = 33.58) without its object distance.
