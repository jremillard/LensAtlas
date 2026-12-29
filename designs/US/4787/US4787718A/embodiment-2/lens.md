# Zoom lens, 8 elements, 36 to 68 mm, f/2.88 to 5.26

- lens: US4787718A/embodiment-2
- source: US4787718A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 2.88 to 5.26
- half_field_deg: 62 to 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 36 to 68 mm at f/2.88 to 5.26, with a half field of 62
to 35.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 2.88 | 62 | 5.51 | 1.3 | 11.41 | 7.157839 |
| 2 | 50 | not given | not given | 4.67 | 2.14 | 5.17 | 20.625213 |
| 3 | 68 | 5.26 | 35.3 | 3.8 | 3.01 | 1 | 37.528257 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.444 | 2.57 | 1.62004 / 36.3 | element 1 |
| 2 | -1320.78 | 0.67 | air |  |
| 3 | -30.138 | 1.3 | 1.7725 / 49.6 | element 2 |
| 4 | 23.632 | d4 | air |  |
| 5 | 32.28 | 3.21 | 1.58913 / 61.3 | element 3 |
| 6 | -27.085 | 0.1 | air |  |
| 7 | 41.929 | 3.44 | 1.62004 / 36.4 | element 4 |
| 8 | -17.057 | 0.19 | air |  |
| 9 | -16.39 | 1.3 | 1.80518 / 25.5 | element 5 |
| 10 | 24.147 | d10 | air |  |
| 11 | 32.024 | 3.97 | 1.64769 / 33.8 | element 6 |
| 12 | -25.334 | d12 | air |  |
| 13 | -28.062 | 2.45 | 1.72342 / 38 | element 7 |
| 14 | -21.574 | 8.81 | air |  |
| 15 | -15.846 | 1.5 | 1.6935 / 53.3 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.51 | mm | 0.025 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.3 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 8.65784),
  `bf_2` (calculated 20.6252), `bf_3` (calculated 37.5283). The patent means something else, or the
  number was misread.
