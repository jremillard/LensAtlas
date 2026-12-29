# Zoom lens, 8 elements, 36.023 to 68.795 mm, f/3.5

- lens: US4155629A/example-1
- source: US4155629A
- example: Example 1, in text.md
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
| 1 | 36.023 | 3.5 | 30.9 | 33.561 | 43.221108 |
| 2 | 49.497 | 3.5 | not given | 14.818 | 52.511639 |
| 3 | 68.795 | 3.5 | not given | 0.761 | 65.816423 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.411 | 1.5 | 1.713 / 53.9 | element 1 |
| 2 | 25.766 | 6.1 | air |  |
| 3 | 136.271 | 2.3 | 1.6968 / 55.6 | element 2 |
| 4 | 37.166 | 8.3 | air |  |
| 5 | 34.764 | 3.8 | 1.80518 / 25.5 | element 3 |
| 6 | 51.636 | d6 | air |  |
| 7 | 86.016 | 3.1 | 1.4645 / 65.8 | element 4 |
| 8 | -426.543 | 0.1 | air |  |
| 9 | 32.028 | 5.3 | 1.52 / 70.1 | element 5 |
| 10 | -365.381 | 0.1 | air |  |
| 11 | 20.985 | 5.8 | 1.52 / 70.1 | element 6 |
| 12 | 54.8 | 4 | air |  |
| 13 | -229.491 | 1.5 | 1.80518 / 25.5 | element 7 |
| 14 | 18.432 | 4.5 | air |  |
| 15 | 103.23 | 3.6 | 1.6727 / 32.2 | element 8 |
| 16 | -40.525 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.023 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.286 | mm | 0.173 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 49.497 | mm | 0.198 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.286 | mm | 0.173 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 68.795 | mm | 0.275 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.286 | mm | 0.173 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 52.5116),
  `bf_3` (calculated 65.8164). The patent means something else, or the number was misread.
