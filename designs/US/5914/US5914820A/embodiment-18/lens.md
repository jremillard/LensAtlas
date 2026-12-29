# Zoom lens, 12 elements, 82.5 to 55 mm, f/2.97 to 2.5

- lens: US5914820A/embodiment-18
- source: US5914820A
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.5 to 55
- f_number: 2.97 to 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 82.5 to 55 mm at f/2.97 to 2.5. The table gives 3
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
| 1 | 82.5 | 2.97 | not given | 3 | 23.069 | 10.751257 |
| 2 | 65 | 2.67 | not given | 20.043 | 9.98 | 10.750202 |
| 3 | 55 | 2.5 | not given | 34.652 | 2.5 | 10.74983 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 230.274 | 4 | 1.62041 / 60.29 | element 1 |
| 2 | 43.747 | 12.992 | air |  |
| 3 | 54.128 | 7 | 1.84666 / 23.82 | element 2 |
| 4 | 70.294 | 5.5 | air |  |
| 5 | 878.85 | 3 | 1.62041 / 60.29 | element 3 |
| 6 | 199.785 | d6 | air |  |
| 7 | 72.66 | 5 | 1.618 / 63.39 | element 4 |
| 8 | -220.035 | 0.5 | air |  |
| 9 | 87.713 | 3 | 1.84666 / 23.82 | element 5 |
| 10 | 43.317 | 2 | air |  |
| 11 | 48.919 | 7 | 1.618 / 63.39 | element 6 |
| 12 | -277.691 | d12 | air |  |
| 13 | 37.693 | 6 | 1.84666 / 23.82 | element 7 |
| 14 | 107.578 | 2 | air |  |
| 15 | 103.889 | 3 | 1.80741 / 31.59 | element 8 |
| 16 | 31.574 | 12 | air |  |
| 17 | -68.013 | 4 | 1.84666 / 23.82 | element 9 |
| 18 | 73.566 | 14 | air |  |
| 19 | -488.89 | 9 | 1.62041 / 60.29 | element 10 |
| 20 | -57.701 | 0.1 | air |  |
| 21 | 134.275 | 9 | 1.62041 / 60.29 | element 11 |
| 22 | -208.852 | 0.1 | air |  |
| 23 | 70.235 | 9 | 1.5168 / 64.2 | element 12 |
| 24 | 525.351 | 5 | air |  |
| 25 | infinity | 40 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | lens table of Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.22 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
