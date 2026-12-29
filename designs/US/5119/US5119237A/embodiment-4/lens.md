# Zoom lens, 12 elements, 9.27 to 52.38 mm, f/1.5 to 2.27

- lens: US5119237A/embodiment-4
- source: US5119237A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 52.38
- f_number: 1.5 to 2.27
- half_field_deg: 24.4 to 4.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 9.27 to 52.38 mm at f/1.5 to 2.27, with a half field of
24.4 to 4.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d19 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 1.5 | 24.4 | 1 | 19.278 | 14.637 | 10.124 | 1.359827 |
| 2 | 22.035 | not given | not given | 12.252 | 8.026 | 9.499 | 15.262 | 1.359685 |
| 3 | 52.38 | 2.27 | 4.635 | 19.278 | 1 | 1.913 | 22.849 | 1.358479 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.4754 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 43.2372 | 0.4 | air |  |
| 3 | 54.7653 | 3.2 | 1.60311 / 60.7 | element 2 |
| 4 | -254.75 | 0.2 | air |  |
| 5 | 31.691 | 3.4 | 1.72 / 50.25 | element 3 |
| 6 | 297.4947 | d6 | air |  |
| 7 | 1667.8492 | 0.9 | 1.834 / 37.16 | element 4 |
| 8 | 12.9936 | 2.65 | air |  |
| 9 | -20.7415 | 0.8 | 1.63854 / 55.38 | element 5 |
| 10 | 15.6937 | 3.5 | 1.84666 / 23.78 | element 6 |
| 11 | -142.7071 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 35.2771 | 3.6 | 1.70154 / 41.21 | element 7 |
| 14 | -42.6217 | 0.2 | air |  |
| 15 | 20.2984 | 3.2 | 1.60311 / 60.7 | element 8 |
| 16 | 107.9479 | 1.57 | air |  |
| 17 | -30.2741 | 1 | 1.84666 / 23.78 | element 9 |
| 18 | 18.2629 | 5.8 | 1.70154 / 41.21 | element 10 |
| 19 | -28.3801 | d19 | air |  |
| 20 | 38.3921 | 3.7 | 1.762 / 40.1 | element 11 |
| 21 | -15.061 | 0.5 | air |  |
| 22 | -11.7076 | 1 | 1.801 / 34.97 | element 12 |
| 23 | -166.6666 | 1 | air |  |
| 24 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 25 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 26 | infinity | 1 | air |  |
| 27 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 22.035 | mm | 0.0881 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 52.38 | mm | 0.21 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
