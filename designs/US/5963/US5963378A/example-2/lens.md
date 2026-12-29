# Zoom lens, 14 elements, 1 to 12.05 mm, f/1.65 to 2

- lens: US5963378A/example-2
- source: US5963378A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.05
- f_number: 1.65 to 2
- half_field_deg: 32.6 to 3.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 12.05 mm at f/1.65 to 2, with a half field of 32.6 to 3.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d20 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 32.6 | 0.29 | 5.7 | 1.82 | 0.835954 |
| 2 | 5.18 | not given | not given | 4.5 | 1.49 | 1.07 | 1.58522 |
| 3 | 12.05 | 2 | 3.05 | 5.68 | 0.3 | 1.83 | 0.829135 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.571 | 0.36 | 1.805181 / 25.4 | element 1 |
| 2 | 7.287 | 0.4 | air |  |
| 3 | 12.246 | 1 | 1.696797 / 55.5 | element 2 |
| 4 | -32.68 | 0.04 | air |  |
| 5 | 5.945 | 1.1 | 1.696797 / 55.5 | element 3 |
| 6 | -1305.78 | d6 | air |  |
| 7 | 8.578 | 0.16 | 1.882997 / 40.8 | element 4 |
| 8 | 1.772 | 0.68 | air |  |
| 9 | -2.647 | 0.14 | 1.696797 / 55.5 | element 5 |
| 10 | 3.033 | 0.2 | air |  |
| 11 | 3.638 | 0.46 | 1.846659 / 23.8 | element 6 |
| 12 | -17.452 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | -14.24 | 0.14 | 1.603112 / 60.7 | element 7 |
| 15 | 4.595 | 0.26 | air |  |
| 16 | -9.032 | 0.4 | 1.60342 / 38 | element 8 |
| 17 | -4.333 | 0.6 | air |  |
| 18 | 4.101 | 1.14 | 1.60342 / 38 | element 9 |
| 19 | -2.568 | 0.18 | 1.785896 / 44.2 | element 10 |
| 20 | -9.589 | d20 | air |  |
| 21 | -11.91 | 0.5 | 1.51633 / 64.2 | element 11 |
| 22 | -4.499 | 0.03 | air |  |
| 23 | 11.43 | 0.18 | 1.805181 / 25.4 | element 12 |
| 24 | 2.474 | 1.04 | 1.48749 / 70.2 | element 13 |
| 25 | -22.902 | 0.03 | air |  |
| 26 | 4.228 | 0.68 | 1.48749 / 70.2 | element 14 |
| 27 | -10.421 | 0.8 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.2 |  |
| 29 | infinity | 4 | 1.60342 / 38 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 5.18 | mm | 0.0207 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 12.05 | mm | 0.0482 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
