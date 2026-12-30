# Zoom lens, 10 elements, 100 to 198 mm, f/3.5

- lens: US4329022A/example-3
- source: US4329022A
- example: Example 3, in text.md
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
| 1 | 100 | 3.5 | 42 | 118.66 | 146.234765 |
| 2 | 140 | 3.5 | not given | 51.84 | 180.747452 |
| 3 | 198 | 3.5 | 23.5 | 5.43 | 228.104934 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1060.363 | 19.03 | 1.6668 / 33 | element 1 |
| 2 | -2827.419 | 0.37 | air |  |
| 3 | 322.581 | 8.57 | 1.72342 / 38 | element 2 |
| 4 | 85.14 | 39.23 | air |  |
| 5 | 2120.887 | 14.92 | 1.60323 / 42.3 | element 3 |
| 6 | -285.242 | 1.12 | air |  |
| 7 | -425.887 | 6.69 | 1.7725 / 49.6 | element 4 |
| 8 | 129.194 | 13.35 | air |  |
| 9 | 128.427 | 19.56 | 1.78472 / 25.7 | element 5 |
| 10 | 423.456 | d10 | air |  |
| 11 | 202.379 | 11.96 | 1.63854 / 55.4 | element 6 |
| 12 | -1137.621 | 7.69 | air |  |
| 13 | 99.129 | 15.43 | 1.51633 / 64.1 | element 7 |
| 14 | 323.891 | 0.39 | air |  |
| 15 | 85.242 | 20.16 | 1.51633 / 64.1 | element 8 |
| 16 | 260.564 | 8.47 | air |  |
| 17 | -795.847 | 6.45 | 1.80518 / 25.4 | element 9 |
| 18 | 66.641 | 11.86 | air |  |
| 19 | 237.198 | 21.37 | 1.60323 / 42.3 | element 10 |
| 20 | -124.515 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 198 | mm | 0.792 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 141.153). The
  patent means something else, or the number was misread.
