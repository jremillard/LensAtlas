# Zoom lens, 6 elements, 39.08 to 55 mm, f/3.9 to 5.5

- lens: US4818081A/example-7
- source: US4818081A
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.08 to 55
- f_number: 3.9 to 5.5
- half_field_deg: 28.5 to 21.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use in
compact camera". It has 6 elements with spherical surfaces only. The focal length is 39.08 to 55 mm
at f/3.9 to 5.5, with a half field of 28.5 to 21.7 degrees. The table gives 2 positions.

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
| 1 | 39.08 | 3.9 | 28.5 | 10.53 | 15.067338 |
| 2 | 55 | 5.5 | 21.7 | 2.87 | 36.650558 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.12 | 2.67 | 1.7725 / 49.6 | element 1 |
| 2 | 50.845 | 0.8 | air |  |
| 3 | -46.22 | 1.1 | 1.762 / 40.1 | element 2 |
| 4 | 12.5 | 3.33 | air |  |
| 5 | 26.041 | 3.41 | 1.70154 / 41.2 | element 3 |
| 6 | -9.066 | 2.26 | 1.80518 / 25.4 | element 4 |
| 7 | -17.287 | d7 | air |  |
| 8 | -26.946 | 2.68 | 1.6727 / 32.1 | element 5 |
| 9 | -13.9 | 2.38 | air |  |
| 10 | -11.891 | 1.4 | 1.834 / 37.2 | element 6 |
| 11 | -50.752 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.08 | mm | 0.156 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.07 | mm | 0.0603 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.65 | mm | 0.147 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
