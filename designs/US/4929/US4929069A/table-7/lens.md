# Zoom lens, 6 elements, 36.001 to 68.001 mm, f/4.1 to 7.5

- lens: US4929069A/table-7
- source: US4929069A
- example: Table 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.001 to 68.001
- f_number: 4.1 to 7.5
- half_field_deg: 30.1 to 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 6 elements with spherical
surfaces only. The focal length is 36.001 to 68.001 mm at f/4.1 to 7.5, with a half field of 30.1 to
17.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 36.0007 | 4.1 | 30.1 | 15.1131 | 9.885412 |
| 2 | 50.0009 | not given | not given | 9.1591 | 24.930827 |
| 3 | 68.0011 | 7.5 | 17.8 | 5.1064 | 44.273707 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.283 | 2.5 | 1.6228 / 57 | element 1 |
| 2 | 23.015 | 2.5 | air |  |
| 3 | -17.507 | 6 | 1.80454 / 39.6 | element 2 |
| 4 | 18.125 | 3.8 | 1.51454 / 54.6 | element 3 |
| 5 | -14.547 | 0.2 | air |  |
| 6 | 18.547 | 2 | 1.5168 / 64.1 | element 4 |
| 7 | -53.257 | d7 | air |  |
| 8 | -22.375 | 1.9 | 1.80458 / 25.5 | element 5 |
| 9 | -15.874 | 4 | air |  |
| 10 | -12.436 | 1.3 | 1.79631 / 40.9 | element 6 |
| 11 | -74.835 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0007 | mm | 0.144 | printed | lens table of Table 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.8849 | mm | 0.0395 | printed | lens table of Table 7 in text.md |
| f_2 | focal length | position 2 | 50.0009 | mm | 0.2 | printed | lens table of Table 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.931 | mm | 0.0997 | printed | lens table of Table 7 in text.md |
| f_3 | focal length | position 3 | 68.0011 | mm | 0.272 | printed | lens table of Table 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.2758 | mm | 0.177 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
