# Zoom lens, 12 elements, 82.5 to 55 mm, f/3.01 to 2.5

- lens: US5914820A/embodiment-19
- source: US5914820A
- example: Embodiment 19, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.5 to 55
- f_number: 3.01 to 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 82.5 to 55 mm at f/3.01 to 2.5. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d12 | d26 |
|---|---|---|---|---|---|---|
| 1 | 82.5 | 3.01 | not given | 1.5 | 20.664 | 16.133943 |
| 2 | 65 | 2.69 | not given | 18.911 | 8.469 | 16.134273 |
| 3 | 55 | 2.5 | not given | 33.836 | 1.5 | 16.134323 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1155.375 | 3 | 1.62041 / 60.29 | element 1 |
| 2 | 45.295 | 10 | air |  |
| 3 | -489.891 | 2.7 | 1.62041 / 60.29 | element 2 |
| 4 | 148.763 | 0.1 | air |  |
| 5 | 77.002 | 5 | 1.7552 / 27.51 | element 3 |
| 6 | 509.009 | d6 | air |  |
| 7 | 59.81 | 5 | 1.618 / 63.39 | element 4 |
| 8 | -16136.841 | 0.1 | air |  |
| 9 | 76.557 | 2.2 | 1.84666 / 23.82 | element 5 |
| 10 | 40.218 | 2 | air |  |
| 11 | 48.575 | 5.8 | 1.618 / 63.39 | element 6 |
| 12 | -171.636 | d12 | air |  |
| 13 | 36.489 | 6 | 1.7552 / 27.51 | element 7 |
| 14 | 153.417 | 3 | air |  |
| 15 | 243.127 | 2.2 | 1.74 / 31.72 | element 8 |
| 16 | 30.516 | 11.5 | air |  |
| 17 | -90.478 | 2.2 | 1.84666 / 23.82 | element 9 |
| 18 | 77.337 | 18 | air |  |
| 19 | -289.606 | 7.3 | 1.62041 / 60.29 | element 10 |
| 20 | -57.779 | 0.1 | air |  |
| 21 | 243.162 | 5.7 | 1.62041 / 60.29 | element 11 |
| 22 | -183.238 | 0.1 | air |  |
| 23 | 71.282 | 7.5 | 1.62041 / 60.29 | element 12 |
| 24 | 361.925 | 5 | air |  |
| 25 | infinity | 40 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | lens table of Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.22 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
