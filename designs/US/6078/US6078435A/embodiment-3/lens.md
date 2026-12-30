# Zoom lens, 8 elements, 29 to 77.11 mm, f/4.7 to 6

- lens: US6078435A/embodiment-3
- source: US6078435A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 77.11
- f_number: 4.7 to 6
- half_field_deg: 38.2 to 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 29 to 77.11 mm at f/4.7 to 6, with a half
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
| 1 | 29 | 4.7 | 38.2 | 37.8 | 47.87212 |
| 2 | 55 | 5.4 | 21.6 | 12.95 | 72.663147 |
| 3 | 77.11 | 6 | 15.7 | 5 | 93.746894 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.869 | 3.74 | 1.62096 / 35.9 | element 1 |
| 2 | 787.176 | 0.1 | air |  |
| 3 | 78.962 | 1.8 | 1.8061 / 40.9 | element 2 |
| 4 | 18.795 | 6.99 | air |  |
| 5 | 540.76 | 1.6 | 1.62299 / 58.2 | element 3 |
| 6 | 36.38 | 3.29 | air |  |
| 7 | 28.778 | 3.64 | 1.74077 / 27.8 | element 4 |
| 8 | 68.928 | d8 | air |  |
| 9 | 46.964 | 3.9 | 1.51633 / 64.1 | element 5 |
| 10 | -46.964 | 0.1 | air |  |
| 11 | 18.657 | 3.65 | 1.59551 / 39.2 | element 6 |
| 12 | 65.626 | 1.99 | air |  |
| 13 | -116.5 | 7 | 1.80518 / 25.4 | element 7 |
| 14 | 18.746 | 3.21 | air |  |
| 15 | 119.287 | 3.1 | 1.56732 / 42.8 | element 8 |
| 16 | -30.346 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 47.88 | mm | 0.192 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 72.68 | mm | 0.291 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 77.11 | mm | 0.308 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 93.78 | mm | 0.375 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
