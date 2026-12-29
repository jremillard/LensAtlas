# Zoom lens, 9 elements, 36.023 to 68.795 mm, f/3.5

- lens: US4155629A/example-3
- source: US4155629A
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.023 to 68.795
- f_number: 3.5
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide angle zoom lens system". It has 9 elements
with spherical surfaces only. The focal length is 36.023 to 68.795 mm at f/3.5, with a half field of
30.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d18 |
|---|---|---|---|---|---|
| 1 | 36.023 | 3.5 | 30.9 | 32.883 | 43.093994 |
| 2 | 49.497 | 3.5 | not given | 14.14 | 52.404025 |
| 3 | 68.795 | 3.5 | not given | 0.083 | 65.730904 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.524 | 1.5 | 1.713 / 53.9 | element 1 |
| 2 | 26.068 | 4.9 | air |  |
| 3 | 98.49 | 2.3 | 1.6968 / 55.6 | element 2 |
| 4 | 34.319 | 11.4 | air |  |
| 5 | 33.114 | 3.8 | 1.80518 / 25.5 | element 3 |
| 6 | 43.047 | d6 | air |  |
| 7 | 38.412 | 5 | 1.62041 / 60.3 | element 4 |
| 8 | -273.441 | 0.1 | air |  |
| 9 | 301.136 | 2.4 | 1.62041 / 60.3 | element 5 |
| 10 | -777.16 | 2.5 | air |  |
| 11 | 20.877 | 5.6 | 1.62041 / 60.3 | element 6 |
| 12 | 53.182 | 3 | air |  |
| 13 | -125.912 | 2.5 | 1.80518 / 25.5 | element 7 |
| 14 | 20.055 | 2.9 | air |  |
| 15 | -157.736 | 3.3 | 1.62588 / 35.6 | element 8 |
| 16 | -31.259 | 0.1 | air |  |
| 17 | 58.587 | 2.5 | 1.62588 / 35.6 | element 9 |
| 18 | 168.201 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.023 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.981 | mm | 0.172 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 49.497 | mm | 0.198 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.981 | mm | 0.172 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 68.795 | mm | 0.275 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.981 | mm | 0.172 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 52.404),
  `bf_3` (calculated 65.7309). The patent means something else, or the number was misread.
