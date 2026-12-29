# Zoom lens, 15 elements, 71.8 to 196.8 mm, f/4.5

- lens: US4702567A/example-1
- source: US4702567A
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.8 to 196.8
- f_number: 4.5
- half_field_deg: 16.7 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 71.8 to 196.8 mm at f/4.5, with a half field of 16.7 to 6.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d14 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 71.8 | 4.5 | 16.7 | 0.42 | 34.272 | 20.613 | 16.365 | 36.733 | 49.478522 |
| 2 | 136.7 | 4.5 | not given | 34.752 | 17.652 | 2.902 | 8.537 | 44.561 | 49.472084 |
| 3 | 196.8 | 4.5 | 6.3 | 42.675 | 2.258 | 10.373 | 6.73 | 46.367 | 49.459472 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.48 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 60.49 | 6.75 | 1.618 / 63.4 | element 2 |
| 3 | 200.3 | 0.1 | air |  |
| 4 | 76.83 | 4.8 | 1.60311 / 60.7 | element 3 |
| 5 | 1153.79 | d5 | air |  |
| 6 | 451.02 | 1.5 | 1.6968 / 55.5 | element 4 |
| 7 | 37.87 | 4.23 | air |  |
| 8 | -38.81 | 1.5 | 1.713 / 53.8 | element 5 |
| 9 | 63.08 | 3.4 | 1.84666 / 23.9 | element 6 |
| 10 | -207.38 | d10 | air |  |
| 11 | 109.95 | 6 | 1.7725 / 49.6 | element 7 |
| 12 | -23.71 | 0.8 | 1.85026 / 32.3 | element 8 |
| 13 | -70.59 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -1254.3 | 2.8 | 1.6935 / 53.2 | element 9 |
| 16 | -71.89 | 0.12 | air |  |
| 17 | 36.34 | 4.8 | 1.6935 / 53.2 | element 10 |
| 18 | -88.79 | 1.5 | 1.85026 / 32.3 | element 11 |
| 19 | 68.36 | 1.02 | air |  |
| 20 | -3113.92 | 1 | 1.7725 / 49.6 | element 12 |
| 21 | 31.17 | 3 | 1.84666 / 23.9 | element 13 |
| 22 | 41.54 | d22 | air |  |
| 23 | -42.78 | 2 | 1.6727 / 32.1 | element 14 |
| 24 | -59.31 | 0.2 | air |  |
| 25 | 540.54 | 5 | 1.713 / 53.8 | element 15 |
| 26 | -76.05 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.8 | mm | 0.287 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 136.7 | mm | 0.547 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 196.8 | mm | 0.787 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the range from the small to the large angle, 12.6° first. The large angle
  belongs to the short focal length.
