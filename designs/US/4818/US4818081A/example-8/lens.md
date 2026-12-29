# Zoom lens, 6 elements, 39 to 59 mm, f/4.5 to 6.8

- lens: US4818081A/example-8
- source: US4818081A
- example: Example 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39 to 59
- f_number: 4.5 to 6.8
- half_field_deg: 28.6 to 20.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use in
compact camera". It has 6 elements with spherical surfaces only. The focal length is 39 to 59 mm at
f/4.5 to 6.8, with a half field of 28.6 to 20.4 degrees. The table gives 2 positions.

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
| 1 | 39 | 4.5 | 28.6 | 10.2 | 14.936922 |
| 2 | 59 | 6.8 | 20.4 | 2.89 | 38.651794 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.757 | 2.2 | 1.7725 / 49.6 | element 1 |
| 2 | 53.695 | 1.24 | air |  |
| 3 | -36.993 | 1.1 | 1.8061 / 40.9 | element 2 |
| 4 | 72.48 | 7.23 | air |  |
| 5 | 25.345 | 3.44 | 1.66755 / 41.9 | element 3 |
| 6 | -9.3 | 1.5 | 1.80518 / 25.4 | element 4 |
| 7 | -22.321 | d7 | air |  |
| 8 | -30.666 | 2.33 | 1.80518 / 25.4 | element 5 |
| 9 | -15.911 | 2.83 | air |  |
| 10 | -11.911 | 1.4 | 1.834 / 37.2 | element 6 |
| 11 | -87.014 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.94 | mm | 0.0598 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 59 | mm | 0.236 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.66 | mm | 0.155 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
