# Zoom lens, 7 elements, 36.001 to 68.001 mm, f/4.1 to 7.5

- lens: US4929069A/table-8
- source: US4929069A
- example: Table 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.001 to 68.001
- f_number: 4.1 to 7.5
- half_field_deg: 30.05 to 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements with spherical
surfaces only. The focal length is 36.001 to 68.001 mm at f/4.1 to 7.5, with a half field of 30.05
to 17.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 36.0006 | 4.1 | 30.05 | 12.8795 | 9.667298 |
| 2 | 50.0007 | not given | not given | 6.9255 | 24.706509 |
| 3 | 68.0012 | 7.5 | 17.8 | 2.8727 | 44.039692 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.021 | 2.5 | 1.5186 / 69.9 | element 1 |
| 2 | 28.267 | 2.5 | air |  |
| 3 | -18.935 | 4.5 | 1.80454 / 39.6 | element 2 |
| 4 | 29.135 | 0.4 | air |  |
| 5 | 43.318 | 4 | 1.51454 / 54.6 | element 3 |
| 6 | -15.806 | 0.5 | air |  |
| 7 | 21.293 | 2 | 1.5186 / 69.9 | element 4 |
| 8 | -79.469 | 1.41 | air |  |
| 9 | 119.06 | 1.2 | 1.5168 / 64.1 | element 5 |
| 10 | -322.377 | d10 | air |  |
| 11 | -20.493 | 1.9 | 1.80384 / 33.9 | element 6 |
| 12 | -15.11 | 4 | air |  |
| 13 | -12.12 | 1.3 | 1.80218 / 44.7 | element 7 |
| 14 | -59.65 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0006 | mm | 0.144 | printed | lens table of Table 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.6744 | mm | 0.0387 | printed | lens table of Table 8 in text.md |
| f_2 | focal length | position 2 | 50.0007 | mm | 0.2 | printed | lens table of Table 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.7203 | mm | 0.0989 | printed | lens table of Table 8 in text.md |
| f_3 | focal length | position 3 | 68.0012 | mm | 0.272 | printed | lens table of Table 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.0655 | mm | 0.176 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
