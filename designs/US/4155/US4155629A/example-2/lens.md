# Zoom lens, 8 elements, 36.023 to 68.795 mm, f/3.5

- lens: US4155629A/example-2
- source: US4155629A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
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

A zoom lens by Nippon Kogaku K.K. from the patent "Wide angle zoom lens system". It has 8 elements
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

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 36.023 | 3.5 | 30.9 | 32.854 | 42.678408 |
| 2 | 49.497 | 3.5 | not given | 14.11 | 51.950989 |
| 3 | 68.795 | 3.5 | not given | 0.054 | 65.212845 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.64 | 1.5 | 1.713 / 53.9 | element 1 |
| 2 | 25.862 | 4.9 | air |  |
| 3 | 97.646 | 2.3 | 1.6968 / 55.6 | element 2 |
| 4 | 34.089 | 10.7 | air |  |
| 5 | 32.807 | 3.8 | 1.80518 / 25.5 | element 3 |
| 6 | 43.313 | d6 | air |  |
| 7 | 38.8 | 8.6 | 1.62041 / 60.3 | element 4 |
| 8 | -118.771 | 2.5 | air |  |
| 9 | 21.15 | 4.9 | 1.62041 / 60.3 | element 5 |
| 10 | 67.565 | 2.7 | air |  |
| 11 | -111.186 | 4.2 | 1.80518 / 25.5 | element 6 |
| 12 | 20.265 | 3 | air |  |
| 13 | -100.634 | 3.2 | 1.62588 / 35.6 | element 7 |
| 14 | -29.367 | 0.1 | air |  |
| 15 | 50.024 | 2.5 | 1.62588 / 35.6 | element 8 |
| 16 | 110.281 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.023 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.763 | mm | 0.171 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 49.497 | mm | 0.198 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.763 | mm | 0.171 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 68.795 | mm | 0.275 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.763 | mm | 0.171 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 51.951),
  `bf_3` (calculated 65.2128). The patent means something else, or the number was misread.
