# Zoom lens, 13 elements, 1 to 5.52 mm, f/1.4 to 2

- lens: US4763998A/example-2
- source: US4763998A
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.52
- f_number: 1.4 to 2
- half_field_deg: 25.8 to 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 13 elements with
spherical surfaces only. The focal length is 1 to 5.52 mm at f/1.4 to 2, with a half field of 25.8
to 5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 25.8 | 0.1127 | 2.2738 | 1.6135 | 0.4587 | 0.790194 |
| 2 | 3.11 | not given | not given | 1.6217 | 0.7648 | 0.8188 | 1.2534 | 0.791335 |
| 3 | 5.52 | 2 | 5 | 2.092 | 0.2945 | 0.2411 | 1.8311 | 0.796862 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.1932 | 0.2173 | 1.80518 / 25.4 | element 1 |
| 2 | 5.4181 | 0.6941 | 1.60311 / 60.7 | element 2 |
| 3 | -11.5323 | 0.0181 | air |  |
| 4 | 3.2998 | 0.3561 | 1.62299 / 58.2 | element 3 |
| 5 | 6.3479 | d5 | air |  |
| 6 | -36.2586 | 0.3803 | 1.84666 / 23.9 | element 4 |
| 7 | -2.5477 | 0.1086 | 1.6968 / 55.5 | element 5 |
| 8 | 1.996 | 0.4241 | air |  |
| 9 | -2.0773 | 0.1207 | 1.77256 / 49.6 | element 6 |
| 10 | -19.7915 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 208.1219 | 0.1207 | 1.84666 / 23.9 | element 7 |
| 13 | 2.5604 | 0.4225 | 1.6968 / 55.5 | element 8 |
| 14 | -3.4792 | 0.0181 | air |  |
| 15 | 4.0314 | 0.4467 | 1.7725 / 49.6 | element 9 |
| 16 | -7.6102 | d16 | air |  |
| 17 | -2.0944 | 0.1207 | 1.51633 / 64.1 | element 10 |
| 18 | 12.3126 | 0.9457 | air |  |
| 19 | 6.6933 | 0.4225 | 1.65844 / 50.9 | element 11 |
| 20 | -3.1399 | 0.0181 | air |  |
| 21 | 2.1461 | 0.1207 | 1.84666 / 23.9 | element 12 |
| 22 | 1.4045 | 0.2258 | air |  |
| 23 | 2.4569 | 0.4587 | 1.6968 / 55.5 | element 13 |
| 24 | -7.9511 | 0.2414 | air |  |
| 25 | infinity | 0.664 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 3.11 | mm | 0.0124 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 5.52 | mm | 0.0221 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 3.09262), `f_3`
  (calculated 5.47696). The patent means something else, or the number was misread.
