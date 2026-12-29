# Zoom lens, 8 elements, 28.9 to 77.5 mm, f/3.5 to 4.5

- lens: US4726667A/example-3
- source: US4726667A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 77.5
- f_number: 3.5 to 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Focusing method in optical lens
system with variable focal length". It has 8 elements with spherical surfaces only. The focal length
is 28.9 to 77.5 mm at f/3.5 to 4.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 |
|---|---|---|---|---|---|
| 1 | 28.9 | 3.5 | not given | 49.9 | 44.304942 |
| 2 | 50.2 | not given | not given | 16.37 | 62.386405 |
| 3 | 77.5 | 4.5 | not given | 2.53 | 82.363987 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 239.598 | 3.74 | 1.6583 / 57.3 | element 1 |
| 2 | -618.955 | 0.1 | air |  |
| 3 | 116.304 | 2 | 1.834 / 37.2 | element 2 |
| 4 | 23.78 | 9.16 | air |  |
| 5 | 412.722 | 1.6 | 1.79952 / 42.2 | element 3 |
| 6 | 48.455 | 2.12 | air |  |
| 7 | 38.135 | 4.26 | 1.84666 / 23.9 | element 4 |
| 8 | 170.176 | d8 | air |  |
| 9 | 52.131 | 3.7 | 1.734 / 51.5 | element 5 |
| 10 | -99.505 | 0.1 | air |  |
| 11 | 23.81 | 4.04 | 1.651 / 56.2 | element 6 |
| 12 | 64.313 | 2.69 | air |  |
| 13 | -146.487 | 8.48 | 1.80518 / 25.4 | element 7 |
| 14 | 21.372 | 2.44 | air |  |
| 15 | 228.382 | 3.03 | 1.54072 / 47.2 | element 8 |
| 16 | -28.869 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50.2 | mm | 0.201 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 77.5 | mm | 0.31 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 51.9992).
  Another table of the patent prints 52.0 for this position, which agrees with the spaces.
