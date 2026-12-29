# Zoom lens, 6 elements, 36.067 to 68.079 mm, f/4.1 to 7.5

- lens: US4929069A/table-3
- source: US4929069A
- example: Table 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.067 to 68.079
- f_number: 4.1 to 7.5
- half_field_deg: 30.3 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 6 elements with spherical
surfaces only. The focal length is 36.067 to 68.079 mm at f/4.1 to 7.5, with a half field of 30.3 to
17.75 degrees. The table gives 3 positions.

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
| 1 | 36.0672 | 4.1 | 30.3 | 14.292 | 9.507592 |
| 2 | 49.9999 | not given | not given | 8.362 | 24.493376 |
| 3 | 68.0792 | 7.5 | 17.75 | 4.2854 | 43.940934 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.87 | 2.5 | 1.5186 / 69.9 | element 1 |
| 2 | 27.442 | 2.5 | air |  |
| 3 | -17.471 | 6 | 1.79631 / 40.9 | element 2 |
| 4 | 27.982 | 0.3 | air |  |
| 5 | 45.246 | 3 | 1.5186 / 69.9 | element 3 |
| 6 | -14.504 | 0.2 | air |  |
| 7 | 19.187 | 2 | 1.51454 / 54.6 | element 4 |
| 8 | -50.673 | d8 | air |  |
| 9 | -18.644 | 1.9 | 1.80458 / 25.5 | element 5 |
| 10 | -15.153 | 5 | air |  |
| 11 | -12.749 | 1.3 | 1.79631 / 40.9 | element 6 |
| 12 | -56.845 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0672 | mm | 0.144 | printed | lens table of Table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.506 | mm | 0.038 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 49.9999 | mm | 0.2 | printed | lens table of Table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.4895 | mm | 0.098 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 68.0792 | mm | 0.272 | printed | lens table of Table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.9323 | mm | 0.176 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
