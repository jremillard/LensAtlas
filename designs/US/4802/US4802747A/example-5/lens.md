# Zoom lens, 12 elements, 1 to 2.85 mm, f/1.45

- lens: US4802747A/example-5
- source: US4802747A
- example: Example 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.85
- f_number: 1.45
- half_field_deg: 23.25 to 8.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 1 to 2.85 mm at f/1.45, with a half field of 23.25 to
8.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.45 | 23.25 | 0.21 | 1.65 | 0.22 | 0.645398 |
| 2 | 1.56 | 1.45 | not given | 0.75 | 1.11 | 0.15 | 0.711966 |
| 3 | 2.85 | 1.45 | 8.6 | 1.33 | 0.53 | 0.21 | 0.647259 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.198 | 0.13 | 1.80518 / 25.4 | element 1 |
| 2 | 3.07 | 0.67 | 1.51633 / 64.1 | element 2 |
| 3 | -7.761 | 0.02 | air |  |
| 4 | 2.605 | 0.35 | 1.63854 / 55.4 | element 3 |
| 5 | 10.761 | d5 | air |  |
| 6 | -73.838 | 0.11 | 1.6968 / 55.5 | element 4 |
| 7 | 1.204 | 0.29 | air |  |
| 8 | -1.457 | 0.09 | 1.49831 / 65 | element 5 |
| 9 | 1.457 | 0.19 | 1.84666 / 23.9 | element 6 |
| 10 | 3.882 | d10 | air |  |
| 11 | infinity | 0.25 | air | stop |
| 12 | 4.57 | 0.19 | 1.65844 / 50.9 | element 7 |
| 13 | -4.57 | d13 | air |  |
| 14 | 1.614 | 0.31 | 1.65844 / 50.9 | element 8 |
| 15 | -6.2 | 0.03 | air |  |
| 16 | -3.197 | 0.11 | 1.7552 / 27.5 | element 9 |
| 17 | 3.197 | 0.88 | air |  |
| 18 | 10.912 | 0.11 | 1.80518 / 25.4 | element 10 |
| 19 | 1.75 | 0.07 | air |  |
| 20 | 3.196 | 0.31 | 1.60311 / 60.7 | element 11 |
| 21 | -2.529 | 0.02 | air |  |
| 22 | 1.553 | 0.39 | 1.713 / 53.8 | element 12 |
| 23 | -23.091 | 0.22 | air |  |
| 24 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 1.56 | mm | 0.00624 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 2.85 | mm | 0.0114 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- The back focus, with the glass plate at the end counted as the same path in air: 1.25.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
