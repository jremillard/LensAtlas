# Zoom lens, 5 elements, 41.2 to 58.2 mm, f/4.6 to 6.6

- lens: US4772106A/embodiment-1
- source: US4772106A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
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

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 5
elements with spherical surfaces only. The focal length is 41.2 to 58.2 mm at f/4.6 to 6.6, with a
half field of 0.78 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 41.2 | 4.6 | 0.78 | 11.51 | 13.004426 |
| 2 | 58.2 | 6.6 | not given | 2.5 | 33.846764 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.086 | 4.19 | 1.6668 / 33.04 | element 1 |
| 2 | 61.292 | 1.66 | air |  |
| 3 | -62.003 | 1.2 | 1.84666 / 23.78 | element 2 |
| 4 | 9.8 | 2.95 | air |  |
| 5 | 18.293 | 9.83 | 1.62004 / 36.25 | element 3 |
| 6 | -15.273 | 2 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 206.959 | 2.93 | 1.51823 / 58.96 | element 4 |
| 9 | -28.114 | 2.89 | air |  |
| 10 | -18.949 | 1.4 | 1.834 / 37.16 | element 5 |
| 11 | 157.752 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.2 | mm | 0.165 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 58.2 | mm | 0.233 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
