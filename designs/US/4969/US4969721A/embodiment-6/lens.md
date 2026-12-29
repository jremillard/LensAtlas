# Zoom lens, 12 elements, 9.27 to 52.38 mm, f/1.4

- lens: US4969721A/embodiment-6
- source: US4969721A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 52.38
- f_number: 1.4
- half_field_deg: 24.35 to 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 9.27 to 52.38 mm at f/1.4, with a half field of 24.35
to 4.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 1.4 | 24.35 | 0.6 | 0.8 | 35.582 | 0.251703 |
| 2 | 22.04 | 1.4 | not given | 20.994 | 6.621 | 9.367 | 0.251616 |
| 3 | 52.38 | 1.4 | 4.6 | 34.882 | 0.8 | 1.3 | 0.25165 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.204 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 59.2562 | 6.5 | 1.60311 / 60.7 | element 2 |
| 3 | -218.4745 | 0.15 | air |  |
| 4 | 46.7875 | 4.3 | 1.6968 / 55.52 | element 3 |
| 5 | 136.2198 | d5 | air |  |
| 6 | 74.8595 | 0.9 | 1.834 / 37.16 | element 4 |
| 7 | 16.5062 | 4.3 | air |  |
| 8 | -22.9074 | 0.9 | 1.6968 / 55.52 | element 5 |
| 9 | 161.726 | d9 | air |  |
| 10 | 53.4934 | 3 | 1.84666 / 23.78 | element 6 |
| 11 | -39.3515 | 1 | 1.6968 / 55.52 | element 7 |
| 12 | 368.8143 | d12 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | 19.8034 | 4.5 | 1.7725 / 49.66 | element 8 |
| 15 | -59.8241 | 0.75 | air |  |
| 16 | -27.0622 | 1 | 1.84666 / 23.78 | element 9 |
| 17 | 4023.1309 | 9.5718 | air |  |
| 18 | 70.2215 | 4.5 | 1.6968 / 55.52 | element 10 |
| 19 | -27.051 | 0.15 | air |  |
| 20 | 20.5147 | 3 | 1.6968 / 55.52 | element 11 |
| 21 | 204.7427 | 1.6 | air |  |
| 22 | -22.745 | 1 | 1.84666 / 23.78 | element 12 |
| 23 | -134.7313 | 4 | air |  |
| 24 | infinity | 8 | 1.51633 / 64.15 |  |
| 25 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 22.04 | mm | 0.0882 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 52.38 | mm | 0.21 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 21.8922). The
  printed middle focal length is the geometric mean of the two others, not that of the printed
  spaces.
