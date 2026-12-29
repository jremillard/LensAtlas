# Zoom lens, 13 elements, 72.5 to 48.3 mm, f/2.97 to 2.5

- lens: US5914820A/embodiment-3
- source: US5914820A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.5 to 48.3
- f_number: 2.97 to 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 72.5 to 48.3 mm at f/2.97 to 2.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d17 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 72.5 | 2.97 | not given | 3 | 22.882 | 9 | 14.731264 |
| 2 | 59 | 2.67 | not given | 17.269 | 11.556 | 16 | 14.731343 |
| 3 | 48.3 | 2.5 | not given | 34.315 | 2.5 | 21 | 14.731377 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 299.533 | 3 | 1.67 / 57.07 | element 1 |
| 2 | 43.743 | 10 | air |  |
| 3 | -324.13 | 2.5 | 1.67 / 57.07 | element 2 |
| 4 | 83.499 | 0.1 | air |  |
| 5 | 60.426 | 7 | 1.65016 / 39.34 | element 3 |
| 6 | -359.476 | d6 | air |  |
| 7 | 78.555 | 6 | 1.618 / 63.39 | element 4 |
| 8 | -160.001 | 1 | air |  |
| 9 | 59.4 | 3 | 1.84666 / 23.82 | element 5 |
| 10 | 35.032 | 2 | air |  |
| 11 | 38.68 | 5 | 1.63854 / 55.62 | element 6 |
| 12 | 253.937 | d12 | air |  |
| 13 | 46.059 | 6 | 1.7552 / 27.51 | element 7 |
| 14 | -161.049 | 2 | 1.61293 / 36.96 | element 8 |
| 15 | 40.296 | 8 | air |  |
| 16 | -100.223 | 3 | 1.68893 / 31.16 | element 9 |
| 17 | 51.666 | d17 | air |  |
| 18 | -162.014 | 3 | 1.80518 / 25.43 | element 10 |
| 19 | 164.804 | 12 | 1.62041 / 60.29 | element 11 |
| 20 | -51.16 | 0.1 | air |  |
| 21 | 133.999 | 7 | 1.62041 / 60.29 | element 12 |
| 22 | -203.262 | 0.1 | air |  |
| 23 | 70.899 | 6 | 1.62041 / 60.29 | element 13 |
| 24 | 178.783 | 5 | air |  |
| 25 | infinity | 40 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.5 | mm | 0.29 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 59 | mm | 0.236 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
