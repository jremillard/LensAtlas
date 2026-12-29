# Zoom lens, 14 elements, 36.04 to 102 mm, f/4.1 to 5.7

- lens: US4917482A/example-1
- source: US4917482A
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 36.04 to 102
- f_number: 4.1 to 5.7
- half_field_deg: 32.3 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens system capable
of high zoom ratio and having coverage of a wide visual field". It has 14 elements with spherical
surfaces only. The focal length is 36.04 to 102 mm at f/4.1 to 5.7, with a half field of 32.3 to
11.7 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 36.04 | 4.1 | 32.3 | 1.15 | 16.35 | 8.666 | 37.77152 |
| 2 | 50 | not given | not given | 6.737 | 12.585 | 11.367 | 36.85359 |
| 3 | 85 | not given | not given | 13.41 | 3.636 | 14.736 | 47.99201 |
| 4 | 102 | 5.7 | 11.7 | 17.754 | 2.5 | 9 | 56.19709 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.706 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 30.62 | 6.551 | 1.6516 / 58.5 | element 2 |
| 3 | 78.922 | 0.1 | air |  |
| 4 | 38.144 | 5.086 | 1.58913 / 61.2 | element 3 |
| 5 | 186.794 | d5 | air |  |
| 6 | 56.199 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 15.503 | 4.469 | air |  |
| 8 | -36.69 | 1.1 | 1.6968 / 55.5 | element 5 |
| 9 | 19.268 | 2.702 | air |  |
| 10 | 25.58 | 2.512 | 1.80518 / 25.4 | element 6 |
| 11 | 322.068 | d11 | air |  |
| 12 | 38.467 | 2.242 | 1.834 / 37.2 | element 7 |
| 13 | -151.719 | 0.1 | air |  |
| 14 | 20.598 | 2.2 | 1.7725 / 49.6 | element 8 |
| 15 | 67.722 | 0.604 | air |  |
| 16 | -209.931 | 1 | 1.80518 / 25.4 | element 9 |
| 17 | 37.63 | 4.7 | air |  |
| 18 | 100.585 | 1.2 | 1.834 / 37.2 | element 10 |
| 19 | 13.775 | 4.038 | 1.48749 / 70.2 | element 11 |
| 20 | -40.975 | 0.266 | air |  |
| 21 | 268.089 | 2.2 | 1.54072 / 47.2 | element 12 |
| 22 | -32.718 | d22 | air |  |
| 23 | -135.195 | 1.3 | 1.8061 / 40.9 | element 13 |
| 24 | 30.293 | 0.608 | air |  |
| 25 | 29.216 | 3.589 | 1.58144 / 40.7 | element 14 |
| 26 | -187.63 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.04 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 102 | mm | 0.408 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.77 | mm | 0.151 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.12 | mm | 0.164 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.99 | mm | 0.192 | printed | lens table of Example 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 56.19 | mm | 0.225 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 46.325), `bf_2`
  (calculated 36.8536). The patent prints spaces for this position that do not give them.
