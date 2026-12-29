# Zoom lens, 8 elements, 39.14 to 104.54 mm, f/4.1 to 8.26

- lens: US5574599A/example-5
- source: US5574599A
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 104.54
- f_number: 4.1 to 8.26
- half_field_deg: 28.95 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and zooming method". It has 8
elements with spherical surfaces only. The focal length is 39.14 to 104.54 mm at f/4.1 to 8.26, with
a half field of 28.95 to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.14 | 4.1 | 28.95 | 22.02 | 9.29 | 22.92033 |
| 2 | 56.67 | not given | not given | 11.18 | 8.13 | 34.412013 |
| 3 | 104.54 | 8.26 | 11.7 | 0.85 | 4.77 | 68.795018 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -97.492 | 1.4 | 1.7725 / 49.6 | element 1 |
| 2 | 21.817 | 2.46 | air |  |
| 3 | 25.643 | 3.5 | 1.69895 / 30.1 | element 2 |
| 4 | 129.338 | d4 | air |  |
| 5 | 44.27 | 2.8 | 1.51633 / 64.2 | element 3 |
| 6 | -44.27 | 0.15 | air |  |
| 7 | 16.584 | 3.86 | 1.51823 / 59 | element 4 |
| 8 | 107.728 | 0.58 | air |  |
| 9 | -75.058 | 7.02 | 1.84666 / 23.9 | element 5 |
| 10 | 18.796 | 0.56 | air |  |
| 11 | 37.364 | 3 | 1.69895 / 30.1 | element 6 |
| 12 | -37.364 | d12 | air |  |
| 13 | -40.954 | 2.5 | 1.6668 / 33 | element 7 |
| 14 | -19.368 | 4.52 | air |  |
| 15 | -15.498 | 1.4 | 1.6968 / 55.5 | element 8 |
| 16 | -116.729 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 56.67 | mm | 0.227 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 104.54 | mm | 0.418 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
