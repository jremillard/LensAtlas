# Zoom lens, 9 elements, 36 to 68.5 mm, f/4

- lens: US4726667A/example-1
- source: US4726667A
- example: Example 1, in text.md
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
| 1 | 36 | 4 | not given | 41.2 | 44.560604 |
| 2 | 50 | 4 | not given | 19.07 | 53.686755 |
| 3 | 68.5 | 4 | not given | 3.7 | 65.744045 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.513 | 1.98 | 1.834 / 37.2 | element 1 |
| 2 | 30.392 | 3.96 | air |  |
| 3 | 79.779 | 1.88 | 1.834 / 37.2 | element 2 |
| 4 | 34.916 | 3.9 | air |  |
| 5 | 35.179 | 5.05 | 1.80518 / 25.4 | element 3 |
| 6 | 110.226 | d6 | air |  |
| 7 | 69.763 | 3.48 | 1.7725 / 49.6 | element 4 |
| 8 | -65.479 | 1 | 1.84666 / 23.9 | element 5 |
| 9 | -82.749 | 0.1 | air |  |
| 10 | 26.956 | 3.33 | 1.7859 / 44.2 | element 6 |
| 11 | 101.679 | 2.04 | air |  |
| 12 | -155.899 | 8.16 | 1.8061 / 40.9 | element 7 |
| 13 | -72.338 | 1.1 | 1.78472 / 25.7 | element 8 |
| 14 | 21.237 | 6.23 | air |  |
| 15 | -159.073 | 2.5 | 1.56732 / 42.8 | element 9 |
| 16 | -28.048 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 68.5 | mm | 0.274 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 30 for the second focal length in the table of spaces, a misprint for 50.
