# Zoom lens, 14 elements, 66.923 to 194.091 mm

- lens: US4568150A/embodiment-5
- source: US4568150A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 66.923 to 194.091
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 66.923 to 194.091 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 66.923 | not given | not given | 2.208 | 36.355 | 10.982 | 43.498342 |
| 2 | 113.901 | not given | not given | 24.448 | 23.26 | 1.8 | 43.519561 |
| 3 | 194.091 | not given | not given | 37.516 | 0.975 | 11.017 | 43.525393 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.97 | 2.6 | 1.78472 / 25.68 | element 1 |
| 2 | 58.416 | 6.8 | 1.6228 / 57.06 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 86.216 | 4.6 | 1.62299 / 58.14 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | -212.454 | 1.7 | 1.7432 / 49.31 | element 4 |
| 7 | 24.101 | 3.4 | 1.78472 / 25.68 | element 5 |
| 8 | 35.649 | 4 | air |  |
| 9 | -53.172 | 1.6 | 1.7725 / 49.66 | element 6 |
| 10 | 95.653 | 0.64 | air |  |
| 11 | 68.31 | 3.2 | 1.78472 / 25.68 | element 7 |
| 12 | -233.917 | d12 | air |  |
| 13 | 117.339 | 5.8 | 1.51112 / 60.48 | element 8 |
| 14 | -30.722 | 2 | 1.78472 / 25.68 | element 9 |
| 15 | -52.837 | d15 | air |  |
| 16 | infinity | 1.8494 | air | stop |
| 17 | 26.7721 | 5.6 | 1.50048 / 65.99 | element 10 |
| 18 | 5065.7532 | 2.2 | air |  |
| 19 | -117.1642 | 2 | 1.8061 / 40.95 | element 11 |
| 20 | 190.9331 | 19.9824 | air |  |
| 21 | 72.4887 | 3.6 | 1.51742 / 52.41 | element 12 |
| 22 | -57.4998 | 10.9196 | air |  |
| 23 | -20.2962 | 1.8 | 1.7725 / 49.66 | element 13 |
| 24 | -108.8218 | 8.4955 | air |  |
| 25 | 89.8728 | 4 | 1.51112 / 60.48 | element 14 |
| 26 | -447.2719 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 66.923 | mm | 0.268 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 113.901 | mm | 0.456 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 194.091 | mm | 0.776 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
