# Zoom lens, 15 elements, 36.1 to 192.3 mm, f/4.3 to 5.6

- lens: US5623364A/prior-design-example
- source: US5623364A
- example: Prior design example, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 192.3
- f_number: 4.3 to 5.6
- half_field_deg: 30.93 to 6.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vibration-proof optical system". It has 15
elements with spherical surfaces only. The focal length is 36.1 to 192.3 mm at f/4.3 to 5.6, with a
half field of 30.93 to 6.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.1 | 4.3 | 30.93 | 1 | 26.0997 | 9.6557 | 10.868 | 40.002473 |
| 2 | 82 | 5 | 14.775 | 22.3558 | 14.3102 | 4.0029 | 25.4772 | 40.001471 |
| 3 | 192.3 | 5.6 | 6.42 | 37.128 | 1 | 1.0489 | 38.2818 | 39.993298 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.4762 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 63.5264 | 7.5 | 1.497 / 81.61 | element 2 |
| 3 | -298.9257 | 0.2 | air |  |
| 4 | 45.3712 | 5.645 | 1.617 / 62.79 | element 3 |
| 5 | 118.7164 | d5 | air |  |
| 6 | 88.5311 | 1.2 | 1.804 / 46.57 | element 4 |
| 7 | 17.8729 | 5.711 | air |  |
| 8 | -36.8519 | 1.2 | 1.7725 / 49.66 | element 5 |
| 9 | 482.4223 | 0.2 | air |  |
| 10 | 34.0995 | 4.563 | 1.80518 / 25.43 | element 6 |
| 11 | -46.6526 | 1.572 | air |  |
| 12 | -32.2022 | 1.2 | 1.7725 / 49.66 | element 7 |
| 13 | 89.4593 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 89.3633 | 3.045 | 1.713 / 53.84 | element 8 |
| 16 | -70.7554 | 0.2 | air |  |
| 17 | 28.7598 | 4.163 | 1.50378 / 66.81 | element 9 |
| 18 | -110.4685 | 1.418 | air |  |
| 19 | -49.2476 | 1.82 | 1.80518 / 25.43 | element 10 |
| 20 | 104.0668 | d20 | air |  |
| 21 | 104.3552 | 4.063 | 1.74 / 28.29 | element 11 |
| 22 | -71.7427 | 2.646 | air |  |
| 23 | 33.1108 | 1.2 | 1.80518 / 25.43 | element 12 |
| 24 | 19.725 | 2.686 | air |  |
| 25 | 82.4287 | 2.984 | 1.48749 / 70.2 | element 13 |
| 26 | -144.2658 | 2.019 | air |  |
| 27 | 19.4733 | 2.419 | 1.53996 / 59.57 | element 14 |
| 28 | 20.9557 | d28 | air |  |
| 29 | -131.5403 | 6 | 1.883 / 40.78 | element 15 |
| 30 | -150.3102 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of the prior design example in text.md |
| f_2 | focal length | position 2 | 82 | mm | 0.328 | printed | lens table of the prior design example in text.md |
| f_3 | focal length | position 3 | 192.3 | mm | 0.769 | printed | lens table of the prior design example in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the older design that the patent compares its examples with.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
