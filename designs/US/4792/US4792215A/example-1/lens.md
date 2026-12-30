# Zoom lens, 7 elements, 36 to 68.5 mm, f/4.1

- lens: US4792215A/example-1
- source: US4792215A
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 68.5
- f_number: 4.1
- half_field_deg: 32.2 to 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements
with spherical surfaces only. The focal length is 36 to 68.5 mm at f/4.1, with a half field of 32.2
to 17.3 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 32.2 | 38.826 | 40.377568 |
| 2 | 68.5 | 4.1 | 17.3 | 4.256 | 59.987475 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.624 | 1.98 | 1.8061 / 40.9 | element 1 |
| 2 | 28.483 | 3.806 | air |  |
| 3 | 57.036 | 1.88 | 1.8044 / 39.6 | element 2 |
| 4 | 30.041 | 2.645 | air |  |
| 5 | 29.662 | 5.459 | 1.80518 / 25.4 | element 3 |
| 6 | 71.946 | d6 | air |  |
| 7 | 38.06 | 3.583 | 1.6935 / 50.8 | element 4 |
| 8 | -134.118 | 0.1 | air |  |
| 9 | 21.7 | 4.89 | 1.6935 / 50.8 | element 5 |
| 10 | 225.222 | 0.56 | air |  |
| 11 | -218.543 | 6.04 | 1.80518 / 25.4 | element 6 |
| 12 | 16.26 | 6.682 | air |  |
| 13 | -256.292 | 2.131 | 1.64769 / 33.8 | element 7 |
| 14 | -37.06 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 68.5 | mm | 0.274 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
