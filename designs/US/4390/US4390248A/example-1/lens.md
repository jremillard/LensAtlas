# Zoom lens, 15 elements, 36.2 to 102 mm, f/3.5

- lens: US4390248A/example-1
- source: US4390248A
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 102
- f_number: 3.5
- half_field_deg: 30.85 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide angle zoom lens". It has 15 elements
with spherical surfaces only. The focal length is 36.2 to 102 mm at f/3.5, with a half field of
30.85 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 18. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.5 | 30.85 | 1.444 | 16.612 | 10.4 | 56.562807 |
| 2 | 70 | 3.5 | not given | 17.051 | 3.009 | 8.4 | 56.557624 |
| 3 | 102 | 3.5 | 12 | 23.459 | 2.924 | 2.073 | 56.565574 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.603 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 46.402 | 6.97 | 1.65844 / 50.9 | element 2 |
| 3 | 127.02 | 0.1 | air |  |
| 4 | 71.531 | 4.24 | 1.6968 / 55.5 | element 3 |
| 5 | 189.422 | 0.1 | air |  |
| 6 | 46.371 | 6.26 | 1.6968 / 55.5 | element 4 |
| 7 | 173.027 | d7 | air |  |
| 8 | 220.423 | 1.6 | 1.83481 / 42.7 | element 5 |
| 9 | 23.904 | 1.81 | air |  |
| 10 | 41.883 | 1.5 | 1.804 / 46.6 | element 6 |
| 11 | 19.011 | 4.6 | air |  |
| 12 | -189.831 | 1.3 | 1.6968 / 55.5 | element 7 |
| 13 | 45.629 | 0.39 | air |  |
| 14 | 28.39 | 4.04 | 1.84666 / 23.9 | element 8 |
| 15 | -6974.39 | d15 | air |  |
| 16 | -34.387 | 1.4 | 1.6968 / 55.5 | element 9 |
| 17 | -91.235 | d17 | air |  |
| 18 | 63.15 | 2.92 | 1.6968 / 55.5 | element 10 |
| 19 | -63.352 | 0.1 | air |  |
| 20 | 28.661 | 4.69 | 1.54072 / 47.2 | element 11 |
| 21 | -35.874 | 1.2 | 1.804 / 46.6 | element 12 |
| 22 | infinity | 6.68 | air |  |
| 23 | -159.879 | 1.5 | 1.84666 / 23.9 | element 13 |
| 24 | 32.418 | 2.3 | air |  |
| 25 | -96.759 | 3.07 | 1.60311 / 60.7 | element 14 |
| 26 | -27.265 | 0.16 | air |  |
| 27 | 42.353 | 3.3 | 1.60311 / 60.7 | element 15 |
| 28 | 4211.79 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in front of the relay lens (the fourth component) and moves when
  the lens zooms, without distances.
