# Zoom lens, 10 elements, 100 to 198 mm, f/3.5

- lens: US4329022A/example-1
- source: US4329022A
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 198
- f_number: 3.5
- half_field_deg: 42 to 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Two group type zoom lens with wide image
angle". It has 10 elements with spherical surfaces only. The focal length is 100 to 198 mm at f/3.5,
with a half field of 42 to 23.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d20 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 42 | 134.13 | 146.919969 |
| 2 | 140 | 3.5 | not given | 57.39 | 179.829044 |
| 3 | 198 | 3.5 | 23.5 | 4.09 | 224.985918 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1761.568 | 10.51 | 1.6228 / 57 | element 1 |
| 2 | -4909.441 | 0.4 | air |  |
| 3 | 413.75 | 9.68 | 1.72342 / 38 | element 2 |
| 4 | 102.351 | 40.77 | air |  |
| 5 | -617.581 | 14.44 | 1.61293 / 37 | element 3 |
| 6 | -204.96 | 1.36 | air |  |
| 7 | -265.984 | 7.26 | 1.7725 / 49.6 | element 4 |
| 8 | 128.702 | 14.84 | air |  |
| 9 | 146.573 | 20.24 | 1.6668 / 33 | element 5 |
| 10 | -837.348 | d10 | air |  |
| 11 | 198.573 | 12.95 | 1.51633 / 64.1 | element 6 |
| 12 | -588.064 | 8.06 | air |  |
| 13 | 104.194 | 13.63 | 1.51633 / 64.1 | element 7 |
| 14 | 390.064 | 0.4 | air |  |
| 15 | 96.625 | 22.14 | 1.51633 / 64.1 | element 8 |
| 16 | 220.726 | 11.13 | air |  |
| 17 | -503.407 | 15.18 | 1.80518 / 25.4 | element 9 |
| 18 | 72.823 | 7.14 | air |  |
| 19 | 292.117 | 11.05 | 1.62606 / 39.1 | element 10 |
| 20 | -117.764 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 198 | mm | 0.792 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 141.163). The
  patent means something else, or the number was misread.
