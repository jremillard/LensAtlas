# Zoom lens, 6 elements, 41.2 to 58.2 mm, f/4.6 to 6.6

- lens: US4772106A/embodiment-2
- source: US4772106A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 41.2 to 58.2
- f_number: 4.6 to 6.6
- half_field_deg: 0.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 6
elements with spherical surfaces only. The focal length is 41.2 to 58.2 mm at f/4.6 to 6.6, with a
half field of 0.78 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 41.2 | 4.6 | 0.78 | 11.678 | 12.99792 |
| 2 | 58.2 | 6.6 | not given | 2.353 | 34.481627 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.909 | 4.2 | 1.7352 / 41.08 | element 1 |
| 2 | 48.227 | 1.66 | air |  |
| 3 | -35.192 | 1 | 1.80518 / 25.43 | element 2 |
| 4 | 15.566 | 3.56 | air |  |
| 5 | 48.548 | 2.4 | 1.56732 / 42.83 | element 3 |
| 6 | -65.407 | 0.15 | air |  |
| 7 | 47.955 | 3 | 1.5927 / 35.29 | element 4 |
| 8 | -20.866 | 2 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -620.617 | 2.96 | 1.53172 / 48.9 | element 5 |
| 11 | -21.732 | 2.44 | air |  |
| 12 | -16.588 | 1.1 | 1.834 / 37.16 | element 6 |
| 13 | 1107.775 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.2 | mm | 0.165 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 58.2 | mm | 0.233 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
