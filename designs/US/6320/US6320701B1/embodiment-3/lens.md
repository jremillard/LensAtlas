# Zoom lens, 11 elements, 7.71 to 74.04 mm, f/2.47

- lens: US6320701B1/embodiment-3
- source: US6320701B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.71 to 74.04
- f_number: 2.47
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Rear-focus-type zoom lens". It has 11
elements with spherical surfaces only. The focal length is 7.71 to 74.04 mm at f/2.47. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.71 | 2.47 | not given | 2.87 | 28.42 | 4.13 | 3.49 | 6.128564 |
| 2 | 74.04 | 2.47 | not given | 29.32 | 1.97 | 7.61 | 0 | 6.13234 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.549 | 2.41 | 1.84665 / 23.8 | element 1 |
| 2 | 37.797 | 8.32 | 1.71299 / 53.8 | element 2 |
| 3 | -341.777 | 0.19 | air |  |
| 4 | 34.746 | 4.87 | 1.62041 / 60.3 | element 3 |
| 5 | 84.466 | d5 | air |  |
| 6 | -296.681 | 0.94 | 1.834 / 37.1 | element 4 |
| 7 | 10.239 | 4.14 | air |  |
| 8 | -50.201 | 1.28 | 1.51823 / 58.9 | element 5 |
| 9 | 10.519 | 3.28 | 1.84665 / 23.8 | element 6 |
| 10 | 32.616 | d10 | air |  |
| 11 | infinity | 1.73 | air | stop |
| 12 | 18.287 | 2.24 | 1.74399 / 44.8 | element 7 |
| 13 | 100.343 | d13 | air |  |
| 14 | 17.833 | 4.44 | 1.62041 / 60.3 | element 8 |
| 15 | 211.808 | 1.38 | air |  |
| 16 | -21.719 | 7.59 | 1.84665 / 23.8 | element 9 |
| 17 | 16.579 | 0.54 | air |  |
| 18 | 44.034 | 2.68 | 1.71299 / 53.8 | element 10 |
| 19 | -21.104 | 0.2 | air |  |
| 20 | 15.992 | 2.64 | 1.755 / 52.3 | element 11 |
| 21 | -1211.31 | d21 | air |  |
| 22 | infinity | 5 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.71 | mm | 0.0308 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.13 | mm | 0.0245 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 74.04 | mm | 0.296 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.13 | mm | 0.037 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
