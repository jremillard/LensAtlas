# Zoom lens, 15 elements, 1 to 20.05 mm, f/1.85 to 3.59

- lens: US5847882A/example-3
- source: US5847882A
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 20.05
- f_number: 1.85 to 3.59
- half_field_deg: 31.45 to 1.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 15 elements
with spherical surfaces only. The focal length is 1 to 20.05 mm at f/1.85 to 3.59, with a half field
of 31.45 to 1.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d15 | d20 | d23 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 31.45 | 0.22 | 5.95 | 1.76 | 0.54 | 2.54 | 1.904819 |
| 2 | 8.45 | not given | not given | 4.59 | 1.58 | 0.79 | 2.93 | 1.12 | 1.924442 |
| 3 | 20.05 | 3.59 | 1.75 | 5.82 | 0.35 | 0.52 | 1.74 | 2.59 | 1.906202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.447 | 0.3 | 1.846659 / 23.8 | element 1 |
| 2 | 7.375 | 0.23 | air |  |
| 3 | 10.645 | 0.84 | 1.603112 / 60.7 | element 2 |
| 4 | -36.5 | 0.05 | air |  |
| 5 | 5.434 | 1.05 | 1.603112 / 60.7 | element 3 |
| 6 | 53.752 | d6 | air |  |
| 7 | 36.191 | 0.15 | 1.882997 / 40.8 | element 4 |
| 8 | 1.718 | 0.5 | air |  |
| 9 | -5.552 | 0.15 | 1.834 / 37.2 | element 5 |
| 10 | 3.669 | 0.27 | air |  |
| 11 | 3.494 | 0.62 | 1.846659 / 23.8 | element 6 |
| 12 | -3.68 | 0.04 | air |  |
| 13 | -3.363 | 0.17 | 1.785896 / 44.2 | element 7 |
| 14 | 15.751 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 14.991 | 0.68 | 1.583126 / 59.4 | element 8 |
| 17 | -4.832 | 0.05 | air |  |
| 18 | 7.603 | 0.93 | 1.719995 / 50.3 | element 9 |
| 19 | -2.73 | 0.25 | 1.846659 / 23.8 | element 10 |
| 20 | -10.068 | d20 | air |  |
| 21 | -4.381 | 0.17 | 1.603112 / 60.7 | element 11 |
| 22 | 2.53 | 0.5 | 1.846659 / 23.8 | element 12 |
| 23 | 3.871 | d23 | air |  |
| 24 | 12.568 | 0.82 | 1.583126 / 59.4 | element 13 |
| 25 | -4.243 | 0.05 | air |  |
| 26 | 3.627 | 0.17 | 1.846659 / 23.8 | element 14 |
| 27 | 2.027 | 0.12 | air |  |
| 28 | 2.151 | 0.87 | 1.51533 / 64.2 | element 15 |
| 29 | -32.087 | 0.5 | air |  |
| 30 | infinity | 1.08 | 1.51633 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.45 | mm | 0.0338 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 20.05 | mm | 0.0802 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 8.50032), `f_3`
  (calculated 20.1513). The patent means something else, or the number was misread.
