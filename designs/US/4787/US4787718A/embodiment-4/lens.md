# Zoom lens, 8 elements, 36 to 68 mm, f/3.18 to 6

- lens: US4787718A/embodiment-4
- source: US4787718A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.18 to 6
- half_field_deg: 62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 36 to 68 mm at f/3.18 to 6, with a half field of 62
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.18 | 62 | 5.77 | 1.3 | 11.71 | 10.967552 |
| 2 | 50 | not given | not given | 4.96 | 2.11 | 5.4 | 26.539364 |
| 3 | 68 | 6 | not given | 4.13 | 2.93 | 1.2 | 46.083767 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.576 | 3.02 | 1.62041 / 60.7 | element 1 |
| 2 | infinity | 1.06 | air |  |
| 3 | -26.855 | 1.3 | 1.76343 / 49.3 | element 2 |
| 4 | 21.584 | d4 | air |  |
| 5 | 31.714 | 2.98 | 1.80518 / 25.5 | element 3 |
| 6 | -28.819 | 0.1 | air |  |
| 7 | 42.035 | 3.25 | 1.507 / 60 | element 4 |
| 8 | -15.715 | 1.3 | 1.80518 / 25.5 | element 5 |
| 9 | 21.544 | d9 | air |  |
| 10 | 29.905 | 3.72 | 1.65722 / 57.3 | element 6 |
| 11 | -22.12 | d11 | air |  |
| 12 | -40.694 | 2.76 | 1.80518 / 25.5 | element 7 |
| 13 | -23.116 | 5.36 | air |  |
| 14 | -15.819 | 1.5 | 1.7725 / 49.6 | element 8 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.77 | mm | 0.025 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.3 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 12.4676),
  `bf_2` (calculated 26.5394), `bf_3` (calculated 46.0838). The patent means something else, or the
  number was misread.
