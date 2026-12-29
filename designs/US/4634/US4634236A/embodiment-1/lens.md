# Zoom lens, 10 elements, 28.7 to 82.9 mm, f/4 to 4.5

- lens: US4634236A/embodiment-1
- source: US4634236A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 82.9
- f_number: 4 to 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system of a
relatively high zoom ratio capable of providing a wide field angle". It has 10 elements with
spherical surfaces only. The focal length is 28.7 to 82.9 mm at f/4 to 4.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1 behind surface 11, the middle of the space.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 28.7 | 4 | not given | 0.95 | 25.76 | 5.96 | 33.661066 |
| 2 | 50 | not given | not given | 15.72 | 10.53 | 11.17 | 38.833918 |
| 3 | 82.9 | 4.5 | not given | 32.53 | 1.5 | 30.26 | 30.629633 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.298 | 1.5 | 1.80518 / 25.2 | element 1 |
| 2 | 46.101 | 6.5 | 1.7425 / 52.9 | element 2 |
| 3 | 288.388 | d3 | air |  |
| 4 | 95.054 | 1 | 1.801 / 46.9 | element 3 |
| 5 | 17.014 | 7.5 | air |  |
| 6 | -178.026 | 0.8 | 1.801 / 46.9 | element 4 |
| 7 | 100.496 | 1.44 | air |  |
| 8 | 28.897 | 3 | 1.80518 / 25.2 | element 5 |
| 9 | 59.98 | d9 | air |  |
| 10 | 25.055 | 2.55 | 1.7425 / 52.9 | element 6 |
| 11 | -126.952 | 2 | air |  |
| 12 | 19.625 | 2 | 1.6405 / 60.2 | element 7 |
| 13 | 35.451 | 1.9 | air |  |
| 14 | -65.234 | 4.49 | 1.80741 / 31.4 | element 8 |
| 15 | 17.383 | 2.68 | air |  |
| 16 | 58.444 | 3.16 | 1.618 / 63 | element 9 |
| 17 | -30.237 | d17 | air |  |
| 18 | -277.984 | 2 | 1.80518 / 25.2 | element 10 |
| 19 | -116.391 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 82.9 | mm | 0.332 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
