# Zoom lens, 17 elements, 36 to 102 mm, f/3.33 to 3.73

- lens: US5654826A/embodiment-3
- source: US5654826A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.33 to 3.73
- half_field_deg: 31.9 to 11.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system having a vibration reduction
function". It has 17 elements with spherical surfaces only. The focal length is 36 to 102 mm at
f/3.33 to 3.73, with a half field of 31.9 to 11.62 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d30 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.33 | 31.9 | 1.28 | 19.86 | 49.25495 |
| 2 | 102 | 3.73 | 11.62 | 39.22 | 1.72 | 67.401108 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1288.781 | 1.5 | 1.805182 / 25.35 | element 1 |
| 2 | 116.44 | 8.9 | 1.51454 / 54.55 | element 2 |
| 3 | -160.5 | 0.2 | air |  |
| 4 | 184.197 | 4 | 1.5168 / 64.1 | element 3 |
| 5 | 382.746 | 0.2 | air |  |
| 6 | 54.363 | 5 | 1.713 / 53.93 | element 4 |
| 7 | 93.059 | d7 | air |  |
| 8 | 71.277 | 1.2 | 1.787971 / 47.47 | element 5 |
| 9 | 21.057 | 5 | air |  |
| 10 | -451.452 | 4.6 | 1.79631 / 40.9 | element 6 |
| 11 | -21.196 | 1 | 1.56384 / 60.69 | element 7 |
| 12 | 65.851 | 4.9 | air |  |
| 13 | -17.663 | 1 | 1.56732 / 42.69 | element 8 |
| 14 | 40.651 | 4.8 | 1.79504 / 28.56 | element 9 |
| 15 | -62.839 | d15 | air |  |
| 16 | 50.139 | 3.4 | 1.620409 / 60.14 | element 10 |
| 17 | -190.272 | 0.2 | air |  |
| 18 | 28.721 | 6.1 | 1.620409 / 60.14 | element 11 |
| 19 | -530.302 | 1.5 | air |  |
| 20 | -46.3 | 1.2 | 1.787971 / 47.47 | element 12 |
| 21 | 155.006 | 0.2 | air |  |
| 22 | 48.284 | 4.5 | 1.62004 / 36.27 | element 13 |
| 23 | -44.812 | 0.2 | air |  |
| 24 | -171.425 | 1.3 | 1.805182 / 25.35 | element 14 |
| 25 | 24.761 | 3 | air |  |
| 26 | 164.062 | 4.1 | 1.5168 / 64.1 | element 15 |
| 27 | -45.5 | 0.2 | air |  |
| 28 | 55.542 | 8.6 | 1.548139 / 45.87 | element 16 |
| 29 | -19.714 | 1.3 | 1.79631 / 40.9 | element 17 |
| 30 | -71.489 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 49.25497 | mm | 0.197 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 102 | mm | 0.408 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 67.40116 | mm | 0.27 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it stands in front of the last lens group. It does not say at what distance, so surface 16
  next to it is used.
