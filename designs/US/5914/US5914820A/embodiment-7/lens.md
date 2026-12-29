# Zoom lens, 12 elements, 72.4 to 48.3 mm, f/2.97 to 2.5

- lens: US5914820A/embodiment-7
- source: US5914820A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.4 to 48.3
- f_number: 2.97 to 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 72.4 to 48.3 mm at f/2.97 to 2.5. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d10 | d15 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 72.4 | 2.97 | not given | 4 | 35.491 | 9 | 12.746883 |
| 2 | 59 | 2.67 | not given | 17.191 | 17.33 | 17 | 12.719251 |
| 3 | 48.3 | 2.5 | not given | 32.988 | 2.5 | 23 | 12.701239 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.982 | 3 | 1.67 / 57.07 | element 1 |
| 2 | 39.202 | 10 | air |  |
| 3 | 641.149 | 2.5 | 1.6709 / 57.07 | element 2 |
| 4 | 62.726 | 0.1 | air |  |
| 5 | 47.393 | 8 | 1.6815 / 36.64 | element 3 |
| 6 | 228.628 | d6 | air |  |
| 7 | 90.814 | 6 | 1.618 / 63.39 | element 4 |
| 8 | -45.723 | 1 | air |  |
| 9 | -41.104 | 2 | 1.84666 / 23.82 | element 5 |
| 10 | -66.311 | d10 | air |  |
| 11 | 50.037 | 9 | 1.71736 / 29.42 | element 6 |
| 12 | -80.09 | 2 | 1.58144 / 40.89 | element 7 |
| 13 | 54.822 | 8 | air |  |
| 14 | -90.855 | 3 | 1.71736 / 29.42 | element 8 |
| 15 | 59.803 | d15 | air |  |
| 16 | -251.215 | 3 | 1.80518 / 25.43 | element 9 |
| 17 | 126.603 | 14 | 1.62041 / 60.29 | element 10 |
| 18 | -53.298 | 0.1 | air |  |
| 19 | 105.096 | 8 | 1.62041 / 60.29 | element 11 |
| 20 | -357.06 | 0.1 | air |  |
| 21 | 62.865 | 8 | 1.62041 / 60.29 | element 12 |
| 22 | 131.911 | 5 | air |  |
| 23 | infinity | 40 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.4 | mm | 0.29 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 59 | mm | 0.236 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
