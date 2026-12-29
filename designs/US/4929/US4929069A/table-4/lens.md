# Zoom lens, 6 elements, 36.001 to 68.001 mm, f/4.1 to 7.5

- lens: US4929069A/table-4
- source: US4929069A
- example: Table 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.001 to 68.001
- f_number: 4.1 to 7.5
- half_field_deg: 30.05 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 6 elements with spherical
surfaces only. The focal length is 36.001 to 68.001 mm at f/4.1 to 7.5, with a half field of 30.05
to 17.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 36.0006 | 4.1 | 30.05 | 14.0178 | 9.421786 |
| 2 | 50.0008 | not given | not given | 8.0638 | 24.467583 |
| 3 | 68.0007 | 7.5 | 17.75 | 4.0111 | 43.811556 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.564 | 2.5 | 1.51823 / 59 | element 1 |
| 2 | 27.044 | 2.5 | air |  |
| 3 | -17.273 | 5.5 | 1.80454 / 39.6 | element 2 |
| 4 | 27.373 | 0.25 | air |  |
| 5 | 41.082 | 3 | 1.51835 / 60.3 | element 3 |
| 6 | -14.174 | 0.2 | air |  |
| 7 | 19.085 | 2 | 1.5168 / 64.1 | element 4 |
| 8 | -52.653 | d8 | air |  |
| 9 | -17.928 | 1.9 | 1.80384 / 33.9 | element 5 |
| 10 | -14.698 | 5 | air |  |
| 11 | -12.286 | 1.3 | 1.7481 / 52.3 | element 6 |
| 12 | -60.199 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0006 | mm | 0.144 | printed | lens table of Table 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.4214 | mm | 0.0377 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 50.0008 | mm | 0.2 | printed | lens table of Table 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.4674 | mm | 0.0979 | printed | lens table of Table 4 in text.md |
| f_3 | focal length | position 3 | 68.0007 | mm | 0.272 | printed | lens table of Table 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.8121 | mm | 0.175 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
