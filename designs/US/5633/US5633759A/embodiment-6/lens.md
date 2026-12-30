# Zoom lens, 14 elements, 102.6 to 390.4 mm, f/4.6 to 6.6

- lens: US5633759A/embodiment-6
- source: US5633759A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.6 to 390.4
- f_number: 4.6 to 6.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 102.6 to 390.4 mm at f/4.6 to 6.6. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d9 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 102.6 | 4.6 | not given | 4 | 57.822 | 25.612 | 38.334316 |
| 2 | 200.1 | 6.3 | not given | 43.092 | 28.879 | 15.463 | 65.85793 |
| 3 | 390.4 | 6.6 | not given | 82.234 | 4.201 | 0.999 | 103.436008 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.857 | 3.3 | 1.7495 / 35.04 | element 1 |
| 2 | 88.7 | 8.5 | 1.4931 / 83.58 | element 2 |
| 3 | -341.041 | 0.2 | air |  |
| 4 | 91.443 | 4.998 | 1.4931 / 83.58 | element 3 |
| 5 | 295.776 | d5 | air |  |
| 6 | -107.238 | 1.8 | 1.713 / 53.93 | element 4 |
| 7 | 66.677 | 5.207 | air |  |
| 8 | 93.472 | 2.989 | 1.7552 / 27.51 | element 5 |
| 9 | -622.96 | d9 | air |  |
| 10 | -66.172 | 1.7 | 1.713 / 53.93 | element 6 |
| 11 | 52.843 | 2.566 | 1.58144 / 40.89 | element 7 |
| 12 | 105.077 | 2.695 | air |  |
| 13 | 1495.908 | 2.8 | 1.48749 / 70.44 | element 8 |
| 14 | -46.707 | 0.2 | air |  |
| 15 | 75.764 | 1.7 | 1.84666 / 23.82 | element 9 |
| 16 | 37.959 | 4.4 | 1.5168 / 64.2 | element 10 |
| 17 | -91.581 | 0.2 | air |  |
| 18 | 41.79 | 4.311 | 1.5168 / 64.2 | element 11 |
| 19 | -91.503 | d19 | air |  |
| 20 | 135.341 | 1.7 | 1.7545 / 51.57 | element 12 |
| 21 | 31.936 | 4.291 | air |  |
| 22 | -147.557 | 4.5 | 1.67339 / 29.25 | element 13 |
| 23 | -21.2 | 1.8 | 1.713 / 53.93 | element 14 |
| 24 | 316.66 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.6 | mm | 0.41 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 200.1 | mm | 0.8 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 390.4 | mm | 1.56 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
