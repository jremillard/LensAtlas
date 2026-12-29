# Zoom lens, 12 elements, 28.7 to 83 mm, f/4.1

- lens: US4516839A/example-1
- source: US4516839A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 83
- f_number: 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 28.7 to 83 mm at f/4.1. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 28.7 | 4.1 | not given | 59.086 | 3 | 9.322 | 38.073452 |
| 2 | 50 | 4.1 | not given | 22.095 | 5.763 | 6.559 | 49.637 |
| 3 | 83 | 4.1 | not given | 1 | 10.823 | 1.499 | 62.893899 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1346.691 | 4 | 1.5168 / 64.12 | element 1 |
| 2 | -175.382 | 0.15 | air |  |
| 3 | 518.632 | 2.5 | 1.80741 / 31.59 | element 2 |
| 4 | 28.654 | 8.6 | air |  |
| 5 | 193.102 | 2.1 | 1.5168 / 64.12 | element 3 |
| 6 | 27.382 | 7.1 | 1.80518 / 25.43 | element 4 |
| 7 | 78.34 | d7 | air |  |
| 8 | 39.131 | 1.5 | 1.80518 / 25.43 | element 5 |
| 9 | 20.79 | 7.5 | 1.67 / 57.07 | element 6 |
| 10 | -76.684 | 0.15 | air |  |
| 11 | 30.675 | 4 | 1.67 / 57.07 | element 7 |
| 12 | 100.011 | d12 | air |  |
| 13 | -183.42 | 3 | 1.7552 / 27.51 | element 8 |
| 14 | -38.057 | 1.3 | 1.6968 / 55.43 | element 9 |
| 15 | 57.414 | 1.8 | air |  |
| 16 | -410.268 | 1.3 | 1.60311 / 60.74 | element 10 |
| 17 | 69.57 | d17 | air |  |
| 18 | 188.113 | 1.2 | 1.807 / 39.71 | element 11 |
| 19 | 15.601 | 6 | 1.6 / 64.38 | element 12 |
| 20 | -43.142 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 83 | mm | 0.332 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that the iris is at the third lens group.
- Field: the text gives a full angle of up to about 76 degrees for the lenses of this invention, not
  for this table.
