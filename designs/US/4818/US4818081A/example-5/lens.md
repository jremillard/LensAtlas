# Zoom lens, 6 elements, 39 to 61 mm, f/3.6 to 5.6

- lens: US4818081A/example-5
- source: US4818081A
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39 to 61
- f_number: 3.6 to 5.6
- half_field_deg: 28.6 to 19.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use in
compact camera". It has 6 elements with spherical surfaces only. The focal length is 39 to 61 mm at
f/3.6 to 5.6, with a half field of 28.6 to 19.8 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39 | 3.6 | 28.6 | 13.286 | 11.996179 |
| 2 | 61 | 5.6 | 19.8 | 2 | 41.345126 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.609 | 2.384 | 1.7725 / 49.6 | element 1 |
| 2 | 56.435 | 0.562 | air |  |
| 3 | -74.178 | 1.3 | 1.762 / 40.1 | element 2 |
| 4 | 13.196 | 5.235 | air |  |
| 5 | 30.928 | 5.5 | 1.70154 / 41.2 | element 3 |
| 6 | -10.888 | 1.3 | 1.80518 / 25.4 | element 4 |
| 7 | -21.039 | d7 | air |  |
| 8 | -40.228 | 3.086 | 1.68893 / 31.1 | element 5 |
| 9 | -17.609 | 2.951 | air |  |
| 10 | -14.142 | 1.61 | 1.834 / 37.2 | element 6 |
| 11 | -94.291 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 61 | mm | 0.244 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.36 | mm | 0.165 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
