# Camera lens, 6 elements, 100 mm, f/1.8

- lens: US4234242A/example-2
- source: US4234242A
- example: Example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Gauss type photographic lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/1.8, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 8.82 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.983 | 6.78 | 1.713 / 53.9 | element 1 |
| 2 | 1224.651 | 0.19 | air |  |
| 3 | 38.186 | 8.72 | 1.713 / 53.9 | element 2 |
| 4 | 64.196 | 3.1 | air |  |
| 5 | 176.021 | 1.94 | 1.64831 / 33.8 | element 3 |
| 6 | 32.091 | 17.64 | air |  |
| 7 | -35.039 | 1.94 | 1.64831 / 33.8 | element 4 |
| 8 | -130.233 | 9.69 | 1.713 / 53.9 | element 5 |
| 9 | -39.922 | 0.19 | air |  |
| 10 | 141.924 | 5.04 | 1.713 / 53.9 | element 6 |
| 11 | -235.31 | 75.027913 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 75 | mm | 0.3 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
