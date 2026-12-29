# Zoom lens, 13 elements, 103.03 to 388.08 mm, f/4.6 to 6.7

- lens: US6101045A/embodiment-11
- source: US6101045A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.03 to 388.08
- f_number: 4.6 to 6.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 103.03 to 388.08 mm at f/4.6 to 6.7. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d15 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103.03 | 4.6 | not given | 1.781 | 55.735 | 4.742 | 42.74 | 30.835846 |
| 2 | 200.05 | 5.6 | not given | 45.208 | 36.385 | 24.092 | 27.45 | 46.127778 |
| 3 | 388.08 | 6.7 | not given | 74.076 | 11.931 | 48.546 | 1.567 | 72.021537 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.745 | 2.746 | 1.7985 / 22.6 | element 1 |
| 2 | 104.321 | 7.25 | 1.51112 / 60.49 | element 2 |
| 3 | -292.52 | 0.2 | air |  |
| 4 | 120.622 | 4.983 | 1.48749 / 70.15 | element 3 |
| 5 | 578.152 | 5 | air |  |
| 6 | -431.624 | 2 | 1.744 / 44.93 | element 4 |
| 7 | -609.184 | d7 | air |  |
| 8 | -128.666 | 1.423 | 1.805 / 40.97 | element 5 |
| 9 | 31.62 | 2.415 | air |  |
| 10 | 37.473 | 3.592 | 1.78472 / 25.7 | element 6 |
| 11 | 868.855 | d11 | air |  |
| 12 | -132.424 | 1.593 | 1.84666 / 23.89 | element 7 |
| 13 | 331.299 | 2.574 | air |  |
| 14 | 237.754 | 5.289 | 1.61772 / 49.82 | element 8 |
| 15 | -45.344 | d15 | air |  |
| 16 | 52.512 | 8 | 1.5168 / 64.2 | element 9 |
| 17 | -42.807 | 1.371 | 1.834 / 37.17 | element 10 |
| 18 | -120.151 | d18 | air |  |
| 19 | 5621.451 | 1.169 | 1.805 / 40.97 | element 11 |
| 20 | 38.089 | 2 | air |  |
| 21 | 206.554 | 1.097 | 1.7725 / 49.77 | element 12 |
| 22 | 28.48 | 3.207 | 1.75 / 25.14 | element 13 |
| 23 | 147.65 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.03 | mm | 0.412 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 200.05 | mm | 0.8 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 388.08 | mm | 1.55 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
