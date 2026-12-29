# Zoom lens, 14 elements, 14 to 42 mm

- lens: US4701034A/embodiment-7
- source: US4701034A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 42
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Large aperture zoom lens system". It has
14 elements with spherical surfaces only. The focal length is 14 to 42 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 14 | not given | not given | 0.6 | 13.8889 | 3.0371 | 23.461465 |
| 2 | 24.25 | not given | not given | 8.068 | 4.363 | 5.106 | 23.451749 |
| 3 | 42 | not given | not given | 13.415 | 3.225 | 0.854 | 23.492752 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.4599 | 1.16 | 1.80518 / 25.43 | element 1 |
| 2 | 29.7582 | 7.3 | 1.6228 / 57.06 | element 2 |
| 3 | -143.3946 | 0.17 | air |  |
| 4 | 29.8304 | 5.6 | 1.62012 / 49.66 | element 3 |
| 5 | 193.5783 | d5 | air |  |
| 6 | -249.6054 | 1.04 | 1.734 / 51.49 | element 4 |
| 7 | 13.429 | 3.95 | air |  |
| 8 | -22.319 | 1.04 | 1.6935 / 53.23 | element 5 |
| 9 | 13.6545 | 3.1 | 1.84666 / 23.88 | element 6 |
| 10 | 395.1326 | d10 | air |  |
| 11 | -29.612 | 1 | 1.6968 / 55.52 | element 7 |
| 12 | -74.5434 | d12 | air |  |
| 13 | 103.8661 | 2.6656 | 1.72916 / 54.68 | element 8 |
| 14 | -26.8147 | 0.5983 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 24.1544 | 3.7803 | 1.6968 / 55.52 | element 9 |
| 17 | 586.5944 | 1.2984 | air |  |
| 18 | -21.4118 | 1 | 1.84666 / 23.88 | element 10 |
| 19 | -175.553 | 6.6556 | air |  |
| 20 | 78.7259 | 1 | 1.80518 / 25.43 | element 11 |
| 21 | 33.7443 | 1.9815 | air |  |
| 22 | -76.7912 | 3.8 | 1.48749 / 70.15 | element 12 |
| 23 | -17.6494 | 0.1342 | air |  |
| 24 | 51.5682 | 3 | 1.48749 / 70.15 | element 13 |
| 25 | -54.5234 | 0.15 | air |  |
| 26 | 33.6811 | 3.7439 | 1.48749 / 70.15 | element 14 |
| 27 | 306.4734 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.95 | mm | 0.007 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 24.25 | mm | 0.097 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.95 | mm | 0.0121 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.95 | mm | 0.021 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 23.4615),
  `bf_2` (calculated 23.4517), `bf_3` (calculated 23.4928). The patent means something else, or the
  number was misread.
