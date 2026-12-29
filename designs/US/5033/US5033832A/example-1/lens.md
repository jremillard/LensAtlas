# Zoom lens, 12 elements, 28.9 to 78 mm, f/4 to 8.2

- lens: US5033832A/example-1
- source: US5033832A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 78
- f_number: 4 to 8.2
- half_field_deg: 37.2 to 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "High zoom-ratio lens system for covering
wide angle for compact camera". It has 12 elements with spherical surfaces only. The focal length is
28.9 to 78 mm at f/4 to 8.2, with a half field of 37.2 to 15.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 28.9 | 4 | 37.2 | 3.5 | 11.42 | 8.561421 |
| 2 | 50 | 6.3 | 23 | 9.9 | 5.63 | 26.764931 |
| 3 | 78 | 8.2 | 15.2 | 16.44 | 2.3 | 47.657198 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 30 | 3.18 | air |  |
| 3 | 35.649 | 7.08 | 1.60311 / 60.7 | element 2 |
| 4 | -34.403 | 0.1 | air |  |
| 5 | 44.447 | 2.95 | 1.51821 / 65 | element 3 |
| 6 | -1296.396 | d6 | air |  |
| 7 | -24.807 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 14.057 | 3.94 | 1.80518 / 25.4 | element 5 |
| 9 | -56.765 | 0.62 | air |  |
| 10 | -26.615 | 1.5 | 1.80518 / 25.4 | element 6 |
| 11 | -36.848 | 3.45 | air |  |
| 12 | 27.649 | 6.7 | 1.51633 / 64.1 | element 7 |
| 13 | -9.804 | 1.35 | 1.80518 / 25.4 | element 8 |
| 14 | -19.205 | 0.1 | air |  |
| 15 | -263.905 | 2 | 1.6968 / 55.5 | element 9 |
| 16 | -29.282 | d16 | air |  |
| 17 | -30.741 | 3.9 | 1.80518 / 25.4 | element 10 |
| 18 | -16.618 | 1.96 | air |  |
| 19 | -18.773 | 1.4 | 1.8061 / 40.9 | element 11 |
| 20 | -38.837 | 3.2 | air |  |
| 21 | -12.254 | 1.4 | 1.834 / 37.2 | element 12 |
| 22 | -52.019 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.55 | mm | 0.0342 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.71 | mm | 0.107 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.56 | mm | 0.19 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is behind the second lens group, so between surfaces 16 and 17, and
  moves with that group. Its distance is not printed.
