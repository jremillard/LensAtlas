# Zoom lens, 11 elements, 7.77 to 74.63 mm, f/2.47

- lens: US6320701B1/embodiment-4
- source: US6320701B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.77 to 74.63
- f_number: 2.47
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Rear-focus-type zoom lens". It has 11
elements with spherical surfaces only. The focal length is 7.77 to 74.63 mm at f/2.47. The table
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
| 1 | 7.77 | 2.47 | not given | 3.04 | 27.77 | 4.88 | 2.73 | 6.835869 |
| 2 | 74.63 | 2.47 | not given | 29.03 | 1.78 | 7.61 | 0 | 6.82291 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.832 | 3 | 1.84665 / 23.8 | element 1 |
| 2 | 35.296 | 8.7 | 1.71299 / 53.8 | element 2 |
| 3 | -405.213 | 0.18 | air |  |
| 4 | 35.301 | 4.58 | 1.62041 / 60.3 | element 3 |
| 5 | 76.398 | d5 | air |  |
| 6 | -245.608 | 1.06 | 1.834 / 37.1 | element 4 |
| 7 | 10.163 | 4.28 | air |  |
| 8 | -49.861 | 1.78 | 1.51823 / 58.9 | element 5 |
| 9 | 10.388 | 3.21 | 1.84665 / 23.8 | element 6 |
| 10 | 29.847 | d10 | air |  |
| 11 | infinity | 0.98 | air | stop |
| 12 | 19.138 | 1.54 | 1.74399 / 44.8 | element 7 |
| 13 | 100.285 | d13 | air |  |
| 14 | 17.34 | 4.13 | 1.62041 / 60.3 | element 8 |
| 15 | 263.633 | 2.14 | air |  |
| 16 | -21.523 | 7.47 | 1.84665 / 23.8 | element 9 |
| 17 | 16.714 | 0.56 | air |  |
| 18 | 44.341 | 2.51 | 1.71299 / 53.8 | element 10 |
| 19 | -21.006 | 0.35 | air |  |
| 20 | 15.743 | 2.69 | 1.755 / 52.3 | element 11 |
| 21 | -896.575 | d21 | air |  |
| 22 | infinity | 5 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.77 | mm | 0.0311 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.84 | mm | 0.0274 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 74.63 | mm | 0.299 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.84 | mm | 0.0373 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
