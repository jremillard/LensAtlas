# Zoom lens, 13 elements, 28.8 to 82.5 mm, f/3.6 to 4.63

- lens: US4591235A/embodiment-3
- source: US4591235A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 3.6 to 4.63
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 28.8 to 82.5 mm at f/3.6 to 4.63, with a
half field of 38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 38 | 44.34 | 3.9 | 18.32 | 43.132298 |
| 2 | 50 | 4 | not given | 15.27 | 11.01 | 11.21 | 50.251861 |
| 3 | 82.5 | 4.63 | not given | 0.8 | 20.72 | 1.5 | 59.94937 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.842 | 1.7 | 1.7725 / 49.8 | element 1 |
| 2 | 30.03 | 10 | air |  |
| 3 | -3969.87 | 5.4 | 1.80741 / 31.6 | element 2 |
| 4 | -67.672 | 0.12 | air |  |
| 5 | -93.265 | 1.6 | 1.7725 / 49.8 | element 3 |
| 6 | 40.451 | 1.8 | air |  |
| 7 | 33.126 | 3 | 1.84666 / 23.9 | element 4 |
| 8 | 46.216 | d8 | air |  |
| 9 | 41.075 | 1.1 | 1.834 / 37.1 | element 5 |
| 10 | 18.877 | 8.8 | 1.6968 / 56.5 | element 6 |
| 11 | -37.861 | 1.1 | 1.75 / 25.1 | element 7 |
| 12 | -97.066 | 0.12 | air |  |
| 13 | 33.45 | 2.7 | 1.618 / 63.5 | element 8 |
| 14 | 151.381 | d14 | air |  |
| 15 | -90.071 | 2.2 | 1.80518 / 25.4 | element 9 |
| 16 | -25.171 | 1 | 1.7495 / 50 | element 10 |
| 17 | 39.435 | d17 | air |  |
| 18 | -2221.97 | 4.5 | 1.671 / 51.7 | element 11 |
| 19 | -27.619 | 0.12 | air |  |
| 20 | 188.554 | 3.2 | 1.67 / 57.1 | element 12 |
| 21 | -70.944 | 2.3 | air |  |
| 22 | -26.428 | 1.4 | 1.7552 / 27.5 | element 13 |
| 23 | -133.035 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full angle of about 76 degrees at the wide end for the lenses of this
  invention, not for this table alone.
- Stop: the text recommends a place at the third lens group, without a distance.
