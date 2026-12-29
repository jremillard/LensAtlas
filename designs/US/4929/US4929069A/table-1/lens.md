# Zoom lens, 6 elements, 36.001 to 68.802 mm, f/4.1 to 7.6

- lens: US4929069A/table-1
- source: US4929069A
- example: Table 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.001 to 68.802
- f_number: 4.1 to 7.6
- half_field_deg: 30.5 to 17.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 6 elements with spherical
surfaces only. The focal length is 36.001 to 68.802 mm at f/4.1 to 7.6, with a half field of 30.5 to
17.55 degrees. The table gives 3 positions.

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
| 1 | 36.0006 | 4.1 | 30.5 | 11.3199 | 9.868208 |
| 2 | 50.0013 | not given | not given | 6.4937 | 23.227357 |
| 3 | 68.8022 | 7.6 | 17.55 | 3.1026 | 41.166766 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.372 | 3 | 1.56384 / 60.7 | element 1 |
| 2 | 37.477 | 2 | air |  |
| 3 | -20.721 | 1.5 | 1.80454 / 39.6 | element 2 |
| 4 | 16.348 | 0.45 | air |  |
| 5 | 18.352 | 7.55 | 1.51835 / 60.3 | element 3 |
| 6 | -16.096 | 2.2 | air |  |
| 7 | 23.475 | 4.5 | 1.51454 / 54.6 | element 4 |
| 8 | -40.863 | d8 | air |  |
| 9 | -22.036 | 1.9 | 1.80458 / 25.5 | element 5 |
| 10 | -17.207 | 5.77 | air |  |
| 11 | -13.148 | 1.3 | 1.90265 / 35.7 | element 6 |
| 12 | -67.882 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0006 | mm | 0.144 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.87 | mm | 0.0395 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 50.0013 | mm | 0.2 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.23 | mm | 0.0929 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 68.8022 | mm | 0.275 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.1707 | mm | 0.165 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
