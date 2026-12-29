# Zoom lens, 10 elements, 8.24 to 23.28 mm, f/2.5 to 2.32

- lens: US5103343A/example-2
- source: US5103343A
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.24 to 23.28
- f_number: 2.5 to 2.32
- half_field_deg: 25.89 to 9.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification lens of rear focus
type". It has 10 elements with spherical surfaces only. The focal length is 8.24 to 23.28 mm at
f/2.5 to 2.32, with a half field of 25.89 to 9.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.24 | 2.5 | 25.895 | 0.97 | 11.38 | 2.98 | 1.8 | 4.022057 |
| 2 | 16.21 | not given | not given | 7.02 | 5.33 | 2.52 | 2.27 | 4.018858 |
| 3 | 23.28 | 2.32 | 9.75 | 10.84 | 1.51 | 4.24 | 0.54 | 4.023274 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.504 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | 21.499 | 4.2 | 1.51633 / 64.1 | element 2 |
| 3 | -74.05 | 0.15 | air |  |
| 4 | 17.198 | 3 | 1.7725 / 49.6 | element 3 |
| 5 | 61.259 | d5 | air |  |
| 6 | -1418.696 | 0.8 | 1.7725 / 49.6 | element 4 |
| 7 | 6.448 | 2.41 | air |  |
| 8 | -133.744 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 15.064 | 0.15 | air |  |
| 10 | 10.396 | 1.8 | 1.84666 / 23.9 | element 6 |
| 11 | 43.858 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 111.454 | 2 | 1.834 / 37.2 | element 7 |
| 14 | -17.483 | 0.15 | air |  |
| 15 | 6.762 | 2.4 | 1.60311 / 60.7 | element 8 |
| 16 | 685.757 | 0.5 | air |  |
| 17 | -31.604 | 2.5 | 1.84666 / 23.9 | element 9 |
| 18 | 6.23 | 0.87 | air |  |
| 19 | 15.541 | 2 | 1.7725 / 49.6 | element 10 |
| 20 | -19.653 | d20 | air |  |
| 21 | infinity | 6 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.24 | mm | 0.033 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.003 | mm | 0.016 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 16.21 | mm | 0.0648 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.003 | mm | 0.016 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 23.28 | mm | 0.0931 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.003 | mm | 0.016 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 4.02206),
  `bf_3` (calculated 4.02327). The patent means something else, or the number was misread.
