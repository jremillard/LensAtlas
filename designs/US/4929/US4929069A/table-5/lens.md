# Zoom lens, 6 elements, 36.007 to 67.999 mm, f/4.1 to 7.5

- lens: US4929069A/table-5
- source: US4929069A
- example: Table 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.007 to 67.999
- f_number: 4.1 to 7.5
- half_field_deg: 30.05 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 6 elements with spherical
surfaces only. The focal length is 36.007 to 67.999 mm at f/4.1 to 7.5, with a half field of 30.05
to 17.7 degrees. The table gives 3 positions.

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
| 1 | 36.0072 | 4.1 | 30.05 | 14.2159 | 8.818404 |
| 2 | 50 | not given | not given | 8.6809 | 22.808285 |
| 3 | 67.9987 | 7.5 | 17.7 | 4.9109 | 40.802777 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.632 | 2.5 | 1.5168 / 64.1 | element 1 |
| 2 | 29.556 | 2.5 | air |  |
| 3 | -17.066 | 6.3 | 1.79631 / 40.9 | element 2 |
| 4 | 25.246 | 0.3 | air |  |
| 5 | 31.544 | 3 | 1.5186 / 69.9 | element 3 |
| 6 | -14.845 | 0.2 | air |  |
| 7 | 20.696 | 2 | 1.51454 / 54.6 | element 4 |
| 8 | -43.209 | d8 | air |  |
| 9 | -19.192 | 1.9 | 1.74077 / 27.6 | element 5 |
| 10 | -15.925 | 6 | air |  |
| 11 | -13.265 | 1.3 | 1.80411 / 46.5 | element 6 |
| 12 | -66.996 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0072 | mm | 0.144 | printed | lens table of Table 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.8173 | mm | 0.0353 | printed | lens table of Table 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Table 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.8068 | mm | 0.0912 | printed | lens table of Table 5 in text.md |
| f_3 | focal length | position 3 | 67.9987 | mm | 0.272 | printed | lens table of Table 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.8013 | mm | 0.163 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
