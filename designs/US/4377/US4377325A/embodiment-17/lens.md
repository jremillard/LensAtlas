# Zoom lens, 8 elements, 103.28 to 193.59 mm

- lens: US4377325A/embodiment-17
- source: US4377325A
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.28 to 193.59
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Bright and compact optical-compensation
type zoom lens system". It has 8 elements with spherical surfaces only. The focal length is 103.28
to 193.59 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 103.28 | not given | not given | 4.908 | 43.74 | 8.179 | 119.490484 |
| 2 | 150 | not given | not given | 26.961 | 21.687 | 30.232 | 119.528348 |
| 3 | 193.59 | not given | not given | 41.761 | 6.887 | 45.032 | 119.529761 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.518 | 2.5 | 1.6398 / 34.5 | element 1 |
| 2 | 46 | 5.74 | 1.641 / 56.9 | element 2 |
| 3 | 198.951 | d3 | air |  |
| 4 | -78.795 | 2.13 | 1.56883 / 56.1 | element 3 |
| 5 | 36.692 | 4.27 | 1.78472 / 25.7 | element 4 |
| 6 | 66.303 | d6 | air |  |
| 7 | 170.898 | 2.67 | 1.72825 / 28.5 | element 5 |
| 8 | 36.304 | 7.48 | 1.697 / 48.5 | element 6 |
| 9 | -89.32 | d9 | air |  |
| 10 | 96.33 | 4 | 1.6516 / 58.7 | element 7 |
| 11 | 249.545 | 2.43 | air |  |
| 12 | -135.661 | 4 | 1.53256 / 45.9 | element 8 |
| 13 | -255.847 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.28 | mm | 0.413 | printed | lens table of Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 193.59 | mm | 0.774 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
