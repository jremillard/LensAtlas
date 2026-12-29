# Zoom lens, 16 elements, 16.5 to 330 mm, f/2.4 to 5.18

- lens: US6674581B2/embodiment-1
- source: US6674581B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 16.5 to 330
- f_number: 2.4 to 5.18
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 16 elements with
spherical surfaces only. The focal length is 16.5 to 330 mm at f/2.4 to 5.18. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 16.5 | 2.4 | not given | 0.976 | 72.15 | 17.195 | 0.000295 |
| 2 | 330 | 5.18 | not given | 75.701 | 10.509 | 4.112 | -0.000624 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.503 | 2.441 | 1.81264 / 25.2 | element 1 |
| 2 | 75.787 | 10.038 | 1.62286 / 60.1 | element 2 |
| 3 | -975.027 | 0.117 | air |  |
| 4 | 73.436 | 6.396 | 1.71615 / 53.7 | element 3 |
| 5 | 194.68 | d5 | air |  |
| 6 | 94.382 | 1.367 | 1.7762 / 49.3 | element 4 |
| 7 | 16.011 | 7.417 | air |  |
| 8 | -69.864 | 1.172 | 1.7762 / 49.3 | element 5 |
| 9 | 69.864 | 0.049 | air |  |
| 10 | 29.084 | 3.799 | 1.81264 / 25.2 | element 6 |
| 11 | 108.952 | d11 | air |  |
| 12 | -35.768 | 1.172 | 1.80811 / 46.3 | element 7 |
| 13 | 64.907 | 2.676 | 1.81264 / 25.2 | element 8 |
| 14 | -346.174 | d14 | air |  |
| 15 | infinity | 2.607 | air | stop |
| 16 | 336.976 | 5.4 | 1.62286 / 60.1 | element 9 |
| 17 | -65.101 | 0.117 | air |  |
| 18 | 143.651 | 4.56 | 1.62286 / 60.1 | element 10 |
| 19 | -143.651 | 0.117 | air |  |
| 20 | 61.422 | 11.093 | 1.48914 / 70.2 | element 11 |
| 21 | -37.634 | 1.562 | 1.81077 / 40.7 | element 12 |
| 22 | -502.377 | 1.094 | air |  |
| 23 | 45.077 | 8.779 | 1.62286 / 60.1 | element 13 |
| 24 | -87.381 | 0.137 | air |  |
| 25 | 464.633 | 4.404 | 1.48914 / 70.2 | element 14 |
| 26 | -75.953 | 1.367 | 1.81077 / 40.7 | element 15 |
| 27 | 29.349 | 12.337 | air |  |
| 28 | 90.467 | 4.424 | 1.62286 / 60.1 | element 16 |
| 29 | -90.467 | 62.212 | air |  |
| 30 | infinity | 5 | 1.51824 / 63.9 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 330 | mm | 1.32 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4 | mm | 0.165 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 0.000295168),
  `bf_2` (calculated -0.000623943). The patent means something else, or the number was misread.
