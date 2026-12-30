# Zoom lens, 13 elements, 1 to 12.39 mm, f/1.85 to 2.85

- lens: US5739961A/example-15
- source: US5739961A
- example: Example 15, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.39
- f_number: 1.85 to 2.85
- half_field_deg: 34.8 to 3.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 1 to 12.39 mm at f/1.85 to 2.85, with a half field of 34.8 to
3.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d20 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 34.8 | 0.17 | 4.62 | 2.26 | 0.9055905 |
| 2 | 3.22 | not given | not given | 2.75 | 2.04 | 1.09 | 2.075064 |
| 3 | 12.39 | 2.85 | 3.21 | 4.47 | 0.33 | 1.83 | 1.337687 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.112 | 0.26 | 1.84666 / 23.8 | element 1 |
| 2 | 5.282 | 1.58 | 1.51742 / 52.4 | element 2 |
| 3 | -12.525 | 0.04 | air |  |
| 4 | 14.996 | 0.77 | 1.60342 / 38 | element 3 |
| 5 | -16.458 | 0.04 | air |  |
| 6 | 5.051 | 0.9 | 1.60342 / 38 | element 4 |
| 7 | -126.345 | d7 | air |  |
| 8 | 6.555 | 0.17 | 1.7725 / 49.6 | element 5 |
| 9 | 1.101 | 0.62 | air |  |
| 10 | -2.133 | 0.15 | 1.6968 / 55.5 | element 6 |
| 11 | 2.712 | 0.07 | air |  |
| 12 | 2.489 | 0.43 | 1.84666 / 23.8 | element 7 |
| 13 | -20.147 | d13 | air |  |
| 14 | infinity | 0.33 | air | stop |
| 15 | 5.804 | 0.65 | 1.63854 / 55.4 | element 8 |
| 16 | -6.142 | 0.03 | air |  |
| 17 | 3.68 | 0.7 | 1.56732 / 42.8 | element 9 |
| 18 | -45.57 | 0.34 | air |  |
| 19 | -4.691 | 0.17 | 1.69895 / 30.1 | element 10 |
| 20 | 6.231 | d20 | air |  |
| 21 | 3.769 | 0.17 | 1.84666 / 23.8 | element 11 |
| 22 | 1.9 | 0.85 | 1.51633 / 64.2 | element 12 |
| 23 | -5.85 | 0.03 | air |  |
| 24 | 6.587 | 0.54 | 1.51633 / 64.2 | element 13 |
| 25 | -9.411 | 1.09 | air |  |
| 26 | infinity | 1.09 | 1.51633 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 15 in text.md |
| f_2 | focal length | position 2 | 3.22 | mm | 0.0129 | printed | lens table of Example 15 in text.md |
| f_3 | focal length | position 3 | 12.39 | mm | 0.0496 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 12.3042). The
  patent means something else, or the number was misread.
