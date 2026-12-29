# Zoom lens, 12 elements, 80 to 200 mm, f/4.5

- lens: US4223981A/embodiment-4
- source: US4223981A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80 to 200
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Telephoto zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 80 to 200 mm at f/4.5. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 80 | 4.5 | not given | 4.621 | 32.186 | 16.079 | 42.61803 |
| 2 | 126.49 | 4.5 | not given | 29.605 | 20.238 | 3.043 | 41.371647 |
| 3 | 200 | 4.5 | not given | 45.406 | 1.346 | 6.134 | 38.358138 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.89 | 1.65 | 1.7552 / 27.5 | element 1 |
| 2 | 59.03 | 6.85 | 1.61375 / 56.3 | element 2 |
| 3 | -1109.13 | 0.12 | air |  |
| 4 | 144.5 | 4 | 1.5168 / 64.2 | element 3 |
| 5 | 1017.259 | d5 | air |  |
| 6 | -280 | 3.4 | 1.7552 / 27.5 | element 4 |
| 7 | -39.06 | 0.9 | 1.5168 / 64.2 | element 5 |
| 8 | 52.03 | 4.1 | air |  |
| 9 | -39.5 | 1.1 | 1.58913 / 61.2 | element 6 |
| 10 | 126.63 | d10 | air |  |
| 11 | 171.444 | 4.15 | 1.62041 / 60.3 | element 7 |
| 12 | -32.52 | 0.9 | 1.7552 / 27.5 | element 8 |
| 13 | -67.311 | d13 | air |  |
| 14 | 38.04 | 5.3 | 1.5168 / 64.2 | element 9 |
| 15 | 795.392 | 1 | air |  |
| 16 | -165.9 | 2 | 1.7495 / 35 | element 10 |
| 17 | -1158.259 | 55.8 | air |  |
| 18 | -23.2 | 2.4 | 1.713 / 53.9 | element 11 |
| 19 | -37.916 | 0.2 | air |  |
| 20 | 67.838 | 5.3 | 1.51823 / 59 | element 12 |
| 21 | -166.027 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.5 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.453 | mm | 0.174 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 126.49 | mm | 0.506 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.453 | mm | 0.174 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 200 | mm | 0.8 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.453 | mm | 0.174 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 42.618),
  `bf_2` (calculated 41.3716), `f_3` (calculated 195.136), `bf_3` (calculated 38.3581). The first
  lens group comes out at 119.72 instead of the printed 121.605, the other groups are right. So one
  number of the first group is probably misprinted: a radius of 55.94 instead of 59.03 for surface 2
  would give all printed values.
