# Zoom lens, 8 elements, 39 to 90.15 mm, f/3.5 to 8.1

- lens: US4984877A/example-2
- source: US4984877A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 90.15
- f_number: 3.5 to 8.1
- half_field_deg: 28.6 to 13.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaishi from the patent "High zoom-ratio/zoom lens system
for use in a compact camera". It has 8 elements with spherical surfaces only. The focal length is 39
to 90.15 mm at f/3.5 to 8.1, with a half field of 28.6 to 13.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 39 | 3.5 | 28.6 | 3.85 | 12.15 | 9.849028 |
| 2 | 60.08 | 5.4 | 19.8 | 4.15 | 6.46 | 28.277936 |
| 3 | 90.15 | 8.1 | 13.5 | 3.85 | 2.94 | 54.659325 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.174 | 2.31 | 1.48749 / 70.2 | element 1 |
| 2 | 54.571 | 2 | air |  |
| 3 | -21.345 | 1.1 | 1.83481 / 42.7 | element 2 |
| 4 | -593.822 | 0.39 | air |  |
| 5 | -61.623 | 6.8 | 1.68893 / 31.1 | element 3 |
| 6 | -21.461 | d6 | air |  |
| 7 | 25.033 | 4.42 | 1.48749 / 70.2 | element 4 |
| 8 | -11.895 | 2.5 | 1.80518 / 25.4 | element 5 |
| 9 | -20.307 | d9 | air |  |
| 10 | -63.691 | 3.07 | 1.80518 / 25.4 | element 6 |
| 11 | -18.5 | 1.3 | air |  |
| 12 | -20.631 | 1.3 | 1.834 / 37.2 | element 7 |
| 13 | -108.408 | 3.67 | air |  |
| 14 | -13.113 | 1.4 | 1.7725 / 49.6 | element 8 |
| 15 | -50.254 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.85 | mm | 0.0394 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 60.08 | mm | 0.24 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.27 | mm | 0.113 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 90.15 | mm | 0.361 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.66 | mm | 0.219 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
