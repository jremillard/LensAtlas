# Zoom lens, 9 elements, 36 to 68.5 mm, f/4

- lens: US4726667A/example-2
- source: US4726667A
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68.5
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Focusing method in optical lens
system with variable focal length". It has 9 elements with spherical surfaces only. The focal length
is 36 to 68.5 mm at f/4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 36 | 4 | not given | 43.7 | 46.265021 |
| 2 | 50 | 4 | not given | 19.49 | 55.284522 |
| 3 | 68.5 | 4 | not given | 2.67 | 67.210877 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.159 | 1.98 | 1.834 / 37.2 | element 1 |
| 2 | 31.314 | 4.83 | air |  |
| 3 | 102.955 | 1.88 | 1.834 / 37.2 | element 2 |
| 4 | 38.625 | 3.63 | air |  |
| 5 | 37.912 | 6 | 1.80518 / 25.4 | element 3 |
| 6 | 159.482 | d6 | air |  |
| 7 | 63.307 | 6.53 | 1.7725 / 49.6 | element 4 |
| 8 | -41.316 | 1.38 | 1.84666 / 23.9 | element 5 |
| 9 | -80.814 | 0.1 | air |  |
| 10 | 29.594 | 3.27 | 1.7725 / 49.6 | element 6 |
| 11 | 70.387 | 2.49 | air |  |
| 12 | -90.022 | 8.02 | 1.51633 / 64.1 | element 7 |
| 13 | -68.087 | 1.1 | 1.6727 / 32.1 | element 8 |
| 14 | 24.009 | 3.99 | air |  |
| 15 | -161.069 | 2.94 | 1.6223 / 53.2 | element 9 |
| 16 | -28.871 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 68.5 | mm | 0.274 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
