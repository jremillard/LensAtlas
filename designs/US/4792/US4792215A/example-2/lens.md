# Zoom lens, 7 elements, 36 to 68.5 mm, f/4.1

- lens: US4792215A/example-2
- source: US4792215A
- example: Example 2, in text.md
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
| 1 | 36 | 4.1 | 32.2 | 39.031 | 41.061815 |
| 2 | 68.5 | 4.1 | 17.3 | 4.243 | 60.821163 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.259 | 1.98 | 1.744 / 44.7 | element 1 |
| 2 | 27.613 | 4.316 | air |  |
| 3 | 61.861 | 1.88 | 1.7495 / 35.3 | element 2 |
| 4 | 30.868 | 2.886 | air |  |
| 5 | 29.874 | 5.415 | 1.76182 / 26.6 | element 3 |
| 6 | 72.468 | d6 | air |  |
| 7 | 39.784 | 3.505 | 1.72 / 50.3 | element 4 |
| 8 | -131.754 | 0.1 | air |  |
| 9 | 21.7 | 5.038 | 1.66892 / 45 | element 5 |
| 10 | 238.059 | 0.589 | air |  |
| 11 | -195.355 | 6.04 | 1.80518 / 25.4 | element 6 |
| 12 | 16.599 | 6.228 | air |  |
| 13 | -217.297 | 2.239 | 1.58144 / 40.8 | element 7 |
| 14 | -33.02 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 68.5 | mm | 0.274 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
