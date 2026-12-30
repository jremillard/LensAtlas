# Zoom lens, 11 elements, 67 to 194 mm

- lens: US4623226A/embodiment-3
- source: US4623226A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 67 to 194
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system having three lens
groups". It has 11 elements with spherical surfaces only. The focal length is 67 to 194 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d20 |
|---|---|---|---|---|---|---|
| 1 | 67 | 4 | not given | 1.7124 | 39.996 | 38.505571 |
| 2 | 114 | 4 | not given | 25.239 | 26.175 | 38.50639 |
| 3 | 194 | 4 | not given | 39.059 | 2.649 | 38.508456 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 521.929 | 4.6 | 1.48749 / 70.2 | element 1 |
| 2 | -148.682 | 0.12 | air |  |
| 3 | 74.46 | 6.7 | 1.48749 / 70.2 | element 2 |
| 4 | -142.408 | 2.45 | 1.78472 / 25.7 | element 3 |
| 5 | -1072.34 | d5 | air |  |
| 6 | -1038.913 | 4.2 | 1.78472 / 25.7 | element 4 |
| 7 | -46.05 | 1.44 | 1.50378 / 66.8 | element 5 |
| 8 | 37.918 | 4.98 | air |  |
| 9 | -37.452 | 1.44 | 1.7432 / 49.3 | element 6 |
| 10 | 558.858 | d10 | air |  |
| 11 | 75.737 | 4.3 | 1.617 / 62.8 | element 7 |
| 12 | -39.819 | 2.4 | air |  |
| 13 | -35.412 | 2 | 1.78472 / 25.7 | element 8 |
| 14 | -88.372 | 0.5 | air |  |
| 15 | 48.024 | 4.98 | 1.6779 / 55.3 | element 9 |
| 16 | 119.043 | 60.027 | air |  |
| 17 | -22.124 | 2.21 | 1.744 / 44.7 | element 10 |
| 18 | -30.941 | 0.15 | air |  |
| 19 | 63.309 | 6.4 | 1.62012 / 49.7 | element 11 |
| 20 | -394.827 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 67 | mm | 0.268 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 114 | mm | 0.456 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is fixed just before the third lens group.
