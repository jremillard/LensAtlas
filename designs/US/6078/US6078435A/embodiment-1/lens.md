# Zoom lens, 8 elements, 29 to 77.2 mm, f/4.7 to 5.8

- lens: US6078435A/embodiment-1
- source: US6078435A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 77.2
- f_number: 4.7 to 5.8
- half_field_deg: 38.1 to 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 29 to 77.2 mm at f/4.7 to 5.8, with a
half field of 38.1 to 15.7 degrees. The table gives 3 positions.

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
| 1 | 29 | 4.7 | 38.1 | 36.41 | 47.479334 |
| 2 | 55 | 5.4 | 21.6 | 10.88 | 71.564623 |
| 3 | 77.2 | 5.8 | 15.7 | 2.7 | 92.099139 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.747 | 3.37 | 1.57501 / 41.5 | element 1 |
| 2 | -1330.318 | 0.1 | air |  |
| 3 | 71.491 | 1.8 | 1.8061 / 40.9 | element 2 |
| 4 | 19.643 | 7 | air |  |
| 5 | 842.201 | 1.6 | 1.51633 / 64.1 | element 3 |
| 6 | 32.791 | 3.45 | air |  |
| 7 | 28.429 | 3.46 | 1.78472 / 25.7 | element 4 |
| 8 | 56.927 | d8 | air |  |
| 9 | 40.976 | 3.5 | 1.62299 / 58.2 | element 5 |
| 10 | -72.11 | 0.1 | air |  |
| 11 | 19.702 | 4 | 1.53172 / 48.9 | element 6 |
| 12 | 92.495 | 0.97 | air |  |
| 13 | -95.389 | 7 | 1.71736 / 29.5 | element 7 |
| 14 | 18.371 | 3.92 | air |  |
| 15 | 152.827 | 3.5 | 1.51633 / 64.1 | element 8 |
| 16 | -27.405 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 47.51 | mm | 0.19 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 71.61 | mm | 0.286 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 77.2 | mm | 0.309 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 92.19 | mm | 0.369 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
