# Zoom lens, 8 elements, 29 to 77.1 mm, f/3.5 to 6

- lens: US6078435A/embodiment-2-lens-table-4
- source: US6078435A
- example: Embodiment 2 lens table 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 77.1
- f_number: 3.5 to 6
- half_field_deg: 38.2 to 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 29 to 77.1 mm at f/3.5 to 6, with a half
field of 38.2 to 15.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 |
|---|---|---|---|---|---|
| 1 | 29 | 3.5 | 38.2 | 37.01 | 47.033955 |
| 2 | 55 | 4.8 | 21.6 | 12.74 | 71.705308 |
| 3 | 77.1 | 6 | 15.7 | 4.99 | 92.6491 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.365 | 3.54 | 1.64769 / 33.8 | element 1 |
| 2 | 345.969 | 0.1 | air |  |
| 3 | 67.607 | 1.8 | 1.8061 / 40.9 | element 2 |
| 4 | 18.877 | 6.94 | air |  |
| 5 | 421.221 | 1.6 | 1.6968 / 55.5 | element 3 |
| 6 | 35.589 | 3.05 | air |  |
| 7 | 28.785 | 3.65 | 1.7552 / 27.5 | element 4 |
| 8 | 69.654 | d8 | air |  |
| 9 | 42.461 | 3.6 | 1.60311 / 60.7 | element 5 |
| 10 | -69.235 | 0.1 | air |  |
| 11 | 18.631 | 3.7 | 1.57501 / 41.5 | element 6 |
| 12 | 70.667 | 1.36 | air |  |
| 13 | -176.921 | 7 | 1.7847 / 26.2 | element 7 |
| 14 | 17.583 | 4.1 | air |  |
| 15 | 100.582 | 3.1 | 1.54072 / 47.2 | element 8 |
| 16 | -31.343 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 2 lens table 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 47.06 | mm | 0.188 | printed | lens table of Embodiment 2 lens table 4 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Embodiment 2 lens table 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 71.72 | mm | 0.287 | printed | lens table of Embodiment 2 lens table 4 in text.md |
| f_3 | focal length | position 3 | 77.1 | mm | 0.308 | printed | lens table of Embodiment 2 lens table 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 92.69 | mm | 0.371 | printed | lens table of Embodiment 2 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
