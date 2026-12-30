# Zoom lens, 8 elements, 20.6 to 38.6 mm, f/2.8

- lens: US4412725A/example-2
- source: US4412725A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 38.6
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Rear stop diaphragm zoom lens".
It has 8 elements with spherical surfaces only. The focal length is 20.6 to 38.6 mm at f/2.8. The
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
| 1 | 20.6 | 2.8 | not given | 31.21 | 23.212218 |
| 2 | 28 | 2.8 | not given | 14.1 | 27.330452 |
| 3 | 38.6 | 2.8 | not given | 1.02 | 33.229454 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.7 | 1.6 | 1.83481 / 42.7 | element 1 |
| 2 | 23.588 | 9.12 | air |  |
| 3 | -54.49 | 1.36 | 1.618 / 63.4 | element 2 |
| 4 | 485 | 0.1 | air |  |
| 5 | 60.078 | 2.43 | 1.80518 / 25.4 | element 3 |
| 6 | 126.23 | d6 | air |  |
| 7 | 75.21 | 3.06 | 1.804 / 46.6 | element 4 |
| 8 | -123.305 | 0.1 | air |  |
| 9 | 19.175 | 4.26 | 1.72916 / 54.7 | element 5 |
| 10 | 50.501 | 0.1 | air |  |
| 11 | 22.534 | 2.53 | 1.618 / 63.4 | element 6 |
| 12 | 37.05 | 2.08 | air |  |
| 13 | -115.546 | 2.94 | 1.80518 / 25.4 | element 7 |
| 14 | 15.718 | 4.44 | air |  |
| 15 | 89.373 | 2.22 | 1.83481 / 42.7 | element 8 |
| 16 | -29.702 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 38.6 | mm | 0.154 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is behind the last lens, at a constant distance from the image. The
  distance is not printed.
