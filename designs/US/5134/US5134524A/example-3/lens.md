# Zoom lens, 12 elements, 1 to 5.63 mm, f/1.94 to 2.45

- lens: US5134524A/example-3
- source: US5134524A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.63
- f_number: 1.94 to 2.45
- half_field_deg: 24.8 to 4.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens". It has 12
elements with spherical surfaces only. The focal length is 1 to 5.63 mm at f/1.94 to 2.45, with a
half field of 24.8 to 4.68 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d17 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.94 | 24.795 | 0.09 | 1.27 | 0.24 | 0.7 | 0.89213 |
| 2 | 2.5 | not given | not given | 1.89 | 0.16 | 0.58 | 0.5 | 1.081349 |
| 3 | 5.63 | 2.45 | 4.685 | 2.94 | 0.15 | 0.14 | 0.97 | 0.619868 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.0952 | 0.1413 | 1.80518 / 25.4 | element 1 |
| 2 | 3.7347 | 0.5326 | 1.51633 / 64.1 | element 2 |
| 3 | -13.0473 | 0.0217 | air |  |
| 4 | 3.0669 | 0.3587 | 1.65844 / 50.9 | element 3 |
| 5 | 10.6658 | d5 | air |  |
| 6 | 3.5481 | 0.087 | 1.834 / 37.2 | element 4 |
| 7 | 0.7775 | 0.2604 | air |  |
| 8 | -0.9545 | 0.087 | 1.51742 / 52.4 | element 5 |
| 9 | 1.3083 | 0.25 | 1.84666 / 23.9 | element 6 |
| 10 | -5.9512 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 4.4207 | 0.3152 | 1.6968 / 55.5 | element 7 |
| 13 | -1.945 | 0.0796 | air |  |
| 14 | -1.3663 | 0.087 | 1.80518 / 25.4 | element 8 |
| 15 | -2.7804 | 0.0163 | air |  |
| 16 | 1.5491 | 0.2065 | 1.51633 / 64.1 | element 9 |
| 17 | 2.8253 | d17 | air |  |
| 18 | 3.7821 | 0.087 | 1.84666 / 23.9 | element 10 |
| 19 | 1.6754 | 0.0834 | air |  |
| 20 | 5.7695 | 0.2717 | 1.62299 / 58.1 | element 11 |
| 21 | -2.1706 | 0.0163 | air |  |
| 22 | 1.9265 | 0.2609 | 1.51633 / 64.1 | element 12 |
| 23 | infinity | 0.5435 | air |  |
| 24 | infinity | 0.6522 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 2.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 5.63 | mm | 0.0225 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
