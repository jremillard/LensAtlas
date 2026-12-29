# Zoom lens, 18 elements, 36 to 101.6 mm, f/4.6 to 5.8

- lens: US5416639A/embodiment-1
- source: US5416639A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.6
- f_number: 4.6 to 5.8
- half_field_deg: 30.95 to 18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 18 elements with
spherical surfaces only. The focal length is 36 to 101.6 mm at f/4.6 to 5.8, with a half field of
30.95 to 18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d19 | d25 | d31 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 4.6 | 30.95 | 36 | 2.6 | 3.18 | 1.7 | 38.409235 |
| 2 | 65.7 | not given | not given | 14.81 | 7.56 | 7.86 | 13.37 | 38.390074 |
| 3 | 101.6 | 5.8 | 18 | 1.85 | 18.81 | 3.07 | 19.67 | 38.38775 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -72.156 | 1.2 | 1.8061 / 40.95 | element 1 |
| 2 | 142.05 | 1.86 | air |  |
| 3 | -161.617 | 3.16 | 1.84666 / 23.78 | element 2 |
| 4 | -52.731 | 3.14 | air |  |
| 5 | -735.474 | 0.78 | 1.8061 / 40.95 | element 3 |
| 6 | 40.851 | 0.12 | air |  |
| 7 | 37.744 | 2.251 | 1.84666 / 23.78 | element 4 |
| 8 | 63.596 | 0.8 | air |  |
| 9 | 54.391 | 0.88 | 1.51633 / 64.15 | element 5 |
| 10 | 43.936 | 1.25 | 1.64769 / 33.8 | element 6 |
| 11 | 36.587 | d11 | air |  |
| 12 | 38.236 | 1.32 | 1.834 / 37.16 | element 7 |
| 13 | 24.89 | 6 | 1.6968 / 55.52 | element 8 |
| 14 | -76.796 | 0.9 | 1.84666 / 23.78 | element 9 |
| 15 | -1067.7 | 0.15 | air |  |
| 16 | 60.226 | 2.39 | 1.6583 / 57.33 | element 10 |
| 17 | -268.566 | 0.3 | air |  |
| 18 | 27.864 | 2.89 | 1.497 / 81.61 | element 11 |
| 19 | 56.307 | d19 | air |  |
| 20 | infinity | 1.584 | air | stop |
| 21 | -55.982 | 1.06 | 1.51821 / 65.04 | element 12 |
| 22 | -108.333 | 4.269 | air |  |
| 23 | 28.952 | 0.78 | 1.50378 / 66.81 | element 13 |
| 24 | 12.615 | 2 | 1.56883 / 56.34 | element 14 |
| 25 | 14.183 | d25 | air |  |
| 26 | -28.024 | 1.623 | 1.50378 / 66.81 | element 15 |
| 27 | -18.34 | 0.15 | air |  |
| 28 | -31.514 | 4.195 | 1.5231 / 50.84 | element 16 |
| 29 | -10.7388 | 0.1 | air |  |
| 30 | -10.66 | 0.8 | 1.834 / 37.16 | element 17 |
| 31 | -26.172 | d31 | air |  |
| 32 | -22.88 | 2.478 | 1.7847 / 26.22 | element 18 |
| 33 | -19.051 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 65.7 | mm | 0.263 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.6 | mm | 0.406 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
