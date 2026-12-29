# Zoom lens, 8 elements, 39 to 61 mm, f/4.1 to 5.6

- lens: US4952038A/example-1
- source: US4952038A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39 to 61
- f_number: 4.1 to 5.6
- half_field_deg: 28.6 to 19.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use in
compact camera". It has 8 elements with spherical surfaces only. The focal length is 39 to 61 mm at
f/4.1 to 5.6, with a half field of 28.6 to 19.4 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4.1 | 28.6 | 2.5 | 16.182 | 8.302849 |
| 2 | 61 | 5.6 | 19.4 | 10.428 | 6.682 | 23.313627 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.307 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 15 | 0 | air |  |
| 3 | 15 | 8.834 | 1.7725 / 49.6 | element 2 |
| 4 | 40.69 | d4 | air |  |
| 5 | -31.543 | 1 | 1.834 / 37.2 | element 3 |
| 6 | 16.189 | 0 | air |  |
| 7 | 16.189 | 1.878 | 1.68893 / 31.1 | element 4 |
| 8 | -105.981 | 3.239 | air |  |
| 9 | 190.317 | 1.6 | 1.6935 / 53.2 | element 5 |
| 10 | -19.108 | 0.606 | air |  |
| 11 | -10.81 | 1 | 1.80518 / 25.4 | element 6 |
| 12 | -25.074 | 0.378 | air |  |
| 13 | -179.891 | 2.084 | 1.7495 / 35.3 | element 7 |
| 14 | -14.573 | d14 | air |  |
| 15 | -17.188 | 1.7 | 1.6968 / 55.5 | element 8 |
| 16 | -75.68 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.3 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 61 | mm | 0.244 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.3 | mm | 0.0932 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
