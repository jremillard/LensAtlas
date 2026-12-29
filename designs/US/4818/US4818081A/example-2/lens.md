# Zoom lens, 6 elements, 39.1 to 63 mm, f/3.5 to 5.6

- lens: US4818081A/example-2
- source: US4818081A
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.1 to 63
- f_number: 3.5 to 5.6
- half_field_deg: 28.5 to 19.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use in
compact camera". It has 6 elements with spherical surfaces only. The focal length is 39.1 to 63 mm
at f/3.5 to 5.6, with a half field of 28.5 to 19.2 degrees. The table gives 2 positions.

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
| 1 | 39.1 | 3.5 | 28.5 | 12.937 | 11.998036 |
| 2 | 63 | 5.6 | 19.2 | 1.855 | 43.053254 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.011 | 2.583 | 1.8061 / 40.9 | element 1 |
| 2 | 55.181 | 0.628 | air |  |
| 3 | -71.814 | 1.3 | 1.834 / 37.2 | element 2 |
| 4 | 13.874 | 5.119 | air |  |
| 5 | 23.026 | 1.3 | 1.80518 / 25.4 | element 3 |
| 6 | 10.447 | 5.5 | 1.70154 / 41.2 | element 4 |
| 7 | -23.411 | d7 | air |  |
| 8 | -29.863 | 2.872 | 1.74077 / 27.8 | element 5 |
| 9 | -16.676 | 3.151 | air |  |
| 10 | -13.506 | 1.61 | 1.834 / 37.2 | element 6 |
| 11 | -66.072 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.06 | mm | 0.172 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
