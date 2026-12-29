# Zoom lens, 6 elements, 39.03 to 60 mm, f/4.1 to 6.4

- lens: US4818081A/example-6
- source: US4818081A
- example: Example 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.03 to 60
- f_number: 4.1 to 6.4
- half_field_deg: 28.6 to 20.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use in
compact camera". It has 6 elements with spherical surfaces only. The focal length is 39.03 to 60 mm
at f/4.1 to 6.4, with a half field of 28.6 to 20.1 degrees. The table gives 2 positions.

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
| 1 | 39.03 | 4.1 | 28.6 | 10.3 | 14.702309 |
| 2 | 60 | 6.4 | 20.1 | 2.88 | 39.524561 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.541 | 2.69 | 1.7859 / 44.2 | element 1 |
| 2 | 66.3 | 0.84 | air |  |
| 3 | -54.85 | 1.1 | 1.79952 / 42.2 | element 2 |
| 4 | 18.58 | 6.25 | air |  |
| 5 | 25.294 | 3.91 | 1.70154 / 41.2 | element 3 |
| 6 | -8.327 | 2.09 | 1.80518 / 25.4 | element 4 |
| 7 | -20.5 | d7 | air |  |
| 8 | -25.16 | 2.42 | 1.80518 / 25.4 | element 5 |
| 9 | -14.42 | 2.76 | air |  |
| 10 | -11.336 | 1.4 | 1.834 / 37.2 | element 6 |
| 11 | -63.45 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.03 | mm | 0.156 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.7 | mm | 0.0588 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.5 | mm | 0.158 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
