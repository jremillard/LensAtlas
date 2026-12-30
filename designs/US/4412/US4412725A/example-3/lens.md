# Zoom lens, 8 elements, 20.5 to 39 mm, f/2.8

- lens: US4412725A/example-3
- source: US4412725A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.5 to 39
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Rear stop diaphragm zoom lens".
It has 8 elements with spherical surfaces only. The focal length is 20.5 to 39 mm at f/2.8. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 20.5 | 2.8 | not given | 38.41 | 23.488052 |
| 2 | 28 | 2.8 | not given | 17.29 | 27.507802 |
| 3 | 39 | 2.8 | not given | 1 | 33.40577 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 211.464 | 5.25 | 1.741 / 52.7 | element 1 |
| 2 | 28.909 | 7.78 | air |  |
| 3 | 203.911 | 1.28 | 1.6968 / 55.5 | element 2 |
| 4 | 112.942 | 0.72 | air |  |
| 5 | 38.33 | 3.27 | 1.80518 / 25.4 | element 3 |
| 6 | 53 | d6 | air |  |
| 7 | 34.28 | 5.02 | 1.755 / 52.3 | element 4 |
| 8 | -103.398 | 0.1 | air |  |
| 9 | 19.175 | 3.28 | 1.72916 / 54.7 | element 5 |
| 10 | 47.4 | 2.38 | air |  |
| 11 | -73.4 | 5.78 | 1.80518 / 25.4 | element 6 |
| 12 | 15.658 | 2.05 | air |  |
| 13 | 224.007 | 2.19 | 1.883 / 40.8 | element 7 |
| 14 | -24.846 | 1.85 | air |  |
| 15 | -10.968 | 1.78 | 1.883 / 40.8 | element 8 |
| 16 | -11.533 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 39 | mm | 0.156 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- Stop: the text says that it is behind the last lens, at a constant distance from the image. The
  distance is not printed.
- The patent prints 2.80 for the focal length of position 2. It is 28.0, as in the other examples
  and as follows from the table.
