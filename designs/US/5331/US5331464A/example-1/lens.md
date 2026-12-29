# Zoom lens, 8 elements, 28.9 to 77.6 mm, f/3.7 to 4.9

- lens: US5331464A/example-1
- source: US5331464A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 77.6
- f_number: 3.7 to 4.9
- half_field_deg: 38.2 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 28.9 to 77.6 mm at f/3.7 to 4.9, with a
half field of 38.2 to 15.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 |
|---|---|---|---|---|---|
| 1 | 28.9 | 3.7 | 38.2 | 47.4 | 43.976535 |
| 2 | 52 | 4.6 | 22.7 | 16.74 | 63.114437 |
| 3 | 77.6 | 4.9 | 15.5 | 4.08 | 84.33191 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 2.88 | 1.72 / 46 | element 1 |
| 2 | -297.746 | 0.1 | air |  |
| 3 | 106.695 | 1.93 | 1.834 / 37.2 | element 2 |
| 4 | 23.311 | 7.08 | air |  |
| 5 | 339.964 | 1.6 | 1.7725 / 49.6 | element 3 |
| 6 | 42.302 | 2.93 | air |  |
| 7 | 36.155 | 4.7 | 1.80518 / 25.4 | element 4 |
| 8 | 174.306 | d8 | air |  |
| 9 | 47.094 | 4.3 | 1.67003 / 47.3 | element 5 |
| 10 | -96.861 | 0.1 | air |  |
| 11 | 20.394 | 5.57 | 1.51454 / 54.7 | element 6 |
| 12 | 352.297 | 0.7 | air |  |
| 13 | -145.314 | 8.59 | 1.80518 / 25.4 | element 7 |
| 14 | 18.53 | 3.3 | air |  |
| 15 | 151.526 | 3.2 | 1.56732 / 42.8 | element 8 |
| 16 | -35.485 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.5 | mm | 0.174 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 52 | mm | 0.208 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.5 | mm | 0.174 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.5 | mm | 0.174 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 43.9765),
  `bf_2` (calculated 63.1144), `bf_3` (calculated 84.3319). The patent means something else, or the
  number was misread.
