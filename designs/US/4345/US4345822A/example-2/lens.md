# Zoom lens, 17 elements, 137 to 588 mm, f/6.7

- lens: US4345822A/example-2
- source: US4345822A
- example: Example 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 137 to 588
- f_number: 6.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens". It has 17
elements with spherical surfaces only. The focal length is 137 to 588 mm at f/6.7. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d22 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 137 | 6.7 | not given | 3.07 | 159.89 | 3.55 | 135.75364 |
| 2 | 400 | 6.7 | not given | 110.94 | 40.57 | 15.01 | 136.820016 |
| 3 | 588 | 6.7 | not given | 159.79 | 1.69 | 5.03 | 136.429612 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 380.579 | 10 | 1.51728 / 69.6 | element 1 |
| 2 | -380.579 | 0.13 | air |  |
| 3 | 210 | 9.7 | 1.497 / 81.3 | element 2 |
| 4 | -370 | 1.47 | air |  |
| 5 | -360 | 5.21 | 1.7725 / 49.6 | element 3 |
| 6 | 191.355 | 7.28 | 1.48749 / 70.1 | element 4 |
| 7 | infinity | d7 | air |  |
| 8 | 384.822 | 2.9 | 1.497 / 81.3 | element 5 |
| 9 | 108.664 | 6.37 | air |  |
| 10 | -170.124 | 2.8 | 1.618 / 63.4 | element 6 |
| 11 | 2037.3 | 2.87 | air |  |
| 12 | -131.719 | 2.89 | 1.71736 / 29.5 | element 7 |
| 13 | -57.789 | 2.79 | 1.618 / 63.4 | element 8 |
| 14 | -624.975 | d14 | air |  |
| 15 | infinity | 4.7 | 1.618 / 63.4 | element 9 |
| 16 | -115.17 | 0.1 | air |  |
| 17 | 144.78 | 7.02 | 1.67 / 57.3 | element 10 |
| 18 | -85 | 2.8 | 1.74077 / 27.8 | element 11 |
| 19 | -712.969 | 0.1 | air |  |
| 20 | 76.282 | 4.79 | 1.618 / 63.4 | element 12 |
| 21 | 448 | 2.68 | 1.60342 / 38 | element 13 |
| 22 | 93 | d22 | air |  |
| 23 | -241 | 3.51 | 1.7725 / 49.6 | element 14 |
| 24 | 82.4 | 0.1 | air |  |
| 25 | 58.481 | 3.48 | 1.68893 / 31.1 | element 15 |
| 26 | 149.326 | 62.64 | air |  |
| 27 | 41.848 | 2.71 | 1.59951 / 39.2 | element 16 |
| 28 | 83.914 | 0.1 | air |  |
| 29 | 54.3 | 1.91 | 1.804 / 46.6 | element 17 |
| 30 | 32.583 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 137 | mm | 0.548 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 400 | mm | 1.6 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 588 | mm | 2.35 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 401.868). The
  printed number is rounded.
