# Zoom lens, 8 elements, 32.1 to 50.2 mm

- lens: US4474436A/example-1
- source: US4474436A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 32.1 to 50.2
- f_number: not given
- half_field_deg: 22.6 to 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogakukogyo Kabushiki Kaisha from the patent "Finite distance zoom lens
system". It has 8 elements with spherical surfaces only. The focal length is 32.1 to 50.2 mm, with a
half field of 22.6 to 13.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 32.1 | not given | 22.6 | 50.33 | 35.802549 |
| 2 | 50.2 | not given | 13.8 | 3 | 42.351814 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1322.943 | 4.5 | 1.72916 / 54.7 | element 1 |
| 2 | -140.878 | 5.51 | air |  |
| 3 | 1475.589 | 2 | 1.834 / 37.2 | element 2 |
| 4 | 29.209 | 5.8 | air |  |
| 5 | 33.591 | 4.5 | 1.80518 / 25.4 | element 3 |
| 6 | 66.896 | d6 | air |  |
| 7 | 25.748 | 2.7 | 1.8061 / 40.9 | element 4 |
| 8 | 84.754 | 0.1 | air |  |
| 9 | 16.542 | 2.7 | 1.7725 / 49.6 | element 5 |
| 10 | 49.702 | 1.68 | air |  |
| 11 | 386.228 | 1.33 | 1.80518 / 25.4 | element 6 |
| 12 | 13.52 | 4.68 | air |  |
| 13 | -79.226 | 3.83 | 1.7725 / 49.6 | element 7 |
| 14 | -34.093 | 0.2 | air |  |
| 15 | -372.101 | 2.5 | 1.8061 / 40.9 | element 8 |
| 16 | -76.432 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.1 | mm | 0.128 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50.2 | mm | 0.201 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
