# Zoom lens, 8 elements, 100 to 173.85 mm, f/3.5

- lens: US4370031A/example-3
- source: US4370031A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 173.85
- f_number: 3.5
- half_field_deg: 29 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom objective of small size". It has 8
elements with spherical surfaces only. The focal length is 100 to 173.85 mm at f/3.5, with a half
field of 29 to 17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 29 | 96.39 | 96.6404 |
| 2 | 141 | 3.5 | not given | 31.01 | 116.169858 |
| 3 | 173.85 | 3.5 | 17.7 | 0.93 | 131.790279 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.61 | 5.13 | 1.6727 / 32.1 | element 1 |
| 2 | 58.405 | 30.83 | air |  |
| 3 | -308.528 | 4.36 | 1.51633 / 64.1 | element 2 |
| 4 | 217.548 | 0.51 | air |  |
| 5 | 89.303 | 8.51 | 1.80518 / 25.4 | element 3 |
| 6 | 136.32 | d6 | air |  |
| 7 | 133.497 | 6.82 | 1.6968 / 55.5 | element 4 |
| 8 | -752.32 | 0.26 | air |  |
| 9 | 57.521 | 8.32 | 1.60311 / 60.7 | element 5 |
| 10 | 189.339 | 3.08 | air |  |
| 11 | 70.772 | 10.65 | 1.60311 / 60.7 | element 6 |
| 12 | 98.344 | 3.15 | air |  |
| 13 | 874.583 | 7.76 | 1.80518 / 25.4 | element 7 |
| 14 | 42.628 | 13.86 | air |  |
| 15 | 203.964 | 6.91 | 1.63636 / 35.4 | element 8 |
| 16 | -138.779 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 141 | mm | 0.564 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 173.85 | mm | 0.695 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
