# Zoom lens, 8 elements, 39 to 68 mm, f/3.5 to 6.3

- lens: US4720179A/embodiment-4
- source: US4720179A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39 to 68
- f_number: 3.5 to 6.3
- half_field_deg: 28.6 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use with a
compact camera". It has 8 elements with spherical surfaces only. The focal length is 39 to 68 mm at
f/3.5 to 6.3, with a half field of 28.6 to 17.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39 | 3.5 | 28.6 | 8.73 | 10.808111 |
| 2 | 68 | 6.3 | 17.7 | 2.102 | 37.866783 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.352 | 2.153 | 1.6968 / 55.5 | element 1 |
| 2 | 48.677 | 1.618 | air |  |
| 3 | -24.35 | 1.3 | 1.834 / 37.2 | element 2 |
| 4 | 113.517 | 1.247 | air |  |
| 5 | -29.243 | 3.293 | 1.762 / 40.1 | element 3 |
| 6 | -20.314 | 2.499 | air |  |
| 7 | 15.672 | 1.3 | 1.80518 / 25.4 | element 4 |
| 8 | 8.802 | 6 | 1.56732 / 42.8 | element 5 |
| 9 | -32.874 | d9 | air |  |
| 10 | -38.845 | 2.929 | 1.80518 / 25.4 | element 6 |
| 11 | -16.322 | 1.459 | air |  |
| 12 | -17.543 | 1.5 | 1.834 / 37.2 | element 7 |
| 13 | -68.469 | 3.102 | air |  |
| 14 | -12.735 | 1.5 | 1.834 / 37.2 | element 8 |
| 15 | -30.797 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.81 | mm | 0.0432 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.86 | mm | 0.151 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
