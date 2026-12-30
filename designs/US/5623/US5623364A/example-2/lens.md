# Zoom lens, 15 elements, 36.1 to 192.3 mm, f/4.3 to 5.6

- lens: US5623364A/example-2
- source: US5623364A
- example: Example 2, in text.md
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
| 1 | 36.1 | 4.3 | 30.93 | 1 | 25.1957 | 9.6206 | 7 | 40.000969 |
| 2 | 82 | 5 | 14.775 | 22.3493 | 13.9273 | 4.1337 | 21.2612 | 40.000869 |
| 3 | 192.3 | 5.6 | 6.42 | 36.5293 | 1 | 1 | 35.1912 | 40.001175 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.6294 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 62.2555 | 7.5 | 1.497 / 81.61 | element 2 |
| 3 | -274.6913 | 0.2 | air |  |
| 4 | 43.468 | 5.565 | 1.617 / 62.79 | element 3 |
| 5 | 103.3114 | d5 | air |  |
| 6 | 93.383 | 1.2 | 1.804 / 46.57 | element 4 |
| 7 | 17.7236 | 5.486 | air |  |
| 8 | -37.0482 | 1.2 | 1.7725 / 49.66 | element 5 |
| 9 | 424.6706 | 0.2 | air |  |
| 10 | 33.4254 | 4.531 | 1.80518 / 25.43 | element 6 |
| 11 | -46.5411 | 1.413 | air |  |
| 12 | -32.3405 | 1.2 | 1.7725 / 49.66 | element 7 |
| 13 | 83.198 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 83.8515 | 3.0234 | 1.713 / 53.84 | element 8 |
| 16 | -75.6075 | 0.2 | air |  |
| 17 | 28.576 | 3.908 | 1.50378 / 66.81 | element 9 |
| 18 | -123.5224 | 2.176 | air |  |
| 19 | -46.435 | 1.2 | 1.80518 / 25.43 | element 10 |
| 20 | 129.9594 | d20 | air |  |
| 21 | 97.52 | 3.333 | 1.74 / 28.29 | element 11 |
| 22 | -69.2242 | 1.585 | air |  |
| 23 | 34.1597 | 1.2 | 1.80518 / 25.43 | element 12 |
| 24 | 19.3285 | 2.717 | air |  |
| 25 | 82.7786 | 3.07 | 1.48749 / 70.2 | element 13 |
| 26 | -122.8171 | 0.729 | air |  |
| 27 | 18.9702 | 2.492 | 1.53996 / 59.57 | element 14 |
| 28 | 20.6302 | d28 | air |  |
| 29 | 585.3164 | 14 | 1.883 / 40.78 | element 15 |
| 30 | 311.1316 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 82 | mm | 0.328 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 192.3 | mm | 0.769 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
