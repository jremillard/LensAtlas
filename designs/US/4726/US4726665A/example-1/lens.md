# Zoom lens, 8 elements, 36 to 68 mm, f/3.5 to 4.5

- lens: US4726665A/example-1
- source: US4726665A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.5 to 4.5
- half_field_deg: 32.3 to 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact wide-angle zoom lens".
It has 8 elements with spherical surfaces only. The focal length is 36 to 68 mm at f/3.5 to 4.5,
with a half field of 32.3 to 17.3 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 32.3 | 35.042 | 2.28 | 37.800016 |
| 2 | 68 | 4.5 | 17.3 | 1.5 | 19.266 | 37.798074 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.87 | 1.65 | 1.834 / 37.2 | element 1 |
| 2 | 26.538 | 2.202 | air |  |
| 3 | 39.33 | 1.53 | 1.7725 / 49.6 | element 2 |
| 4 | 26.57 | 2.752 | air |  |
| 5 | 26.597 | 4.463 | 1.80518 / 25.4 | element 3 |
| 6 | 56.948 | d6 | air |  |
| 7 | 30.766 | 3.035 | 1.713 / 53.8 | element 4 |
| 8 | -118.528 | 2.7 | air |  |
| 9 | 20.453 | 2.839 | 1.72 / 43.7 | element 5 |
| 10 | 181.433 | 0.534 | air |  |
| 11 | -92.385 | 4.194 | 1.80518 / 25.4 | element 6 |
| 12 | 16.051 | 5.49 | air |  |
| 13 | -55.592 | 2.044 | 1.68893 / 31.1 | element 7 |
| 14 | -23.455 | d14 | air |  |
| 15 | -500.003 | 1.5 | 1.51633 / 64.1 | element 8 |
| 16 | 500.003 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.8 | mm | 0.151 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.8 | mm | 0.151 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
