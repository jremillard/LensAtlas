# Camera lens, 6 elements, 100 mm, f/2

- lens: US4234242A/example-1
- source: US4234242A
- example: Example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Gauss type photographic lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.85 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.702 | 6.78 | 1.713 / 53.9 | element 1 |
| 2 | 3682.171 | 0.19 | air |  |
| 3 | 37.399 | 8.72 | 1.713 / 53.9 | element 2 |
| 4 | 61.587 | 2.71 | air |  |
| 5 | 188.525 | 1.94 | 1.64831 / 33.8 | element 3 |
| 6 | 31.585 | 15.7 | air |  |
| 7 | -35.134 | 1.94 | 1.64831 / 33.8 | element 4 |
| 8 | -112.118 | 9.63 | 1.713 / 53.9 | element 5 |
| 9 | -39.574 | 0.19 | air |  |
| 10 | 156.498 | 5.62 | 1.713 / 53.9 | element 6 |
| 11 | -226.066 | 74.837171 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 74.8 | mm | 0.299 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
