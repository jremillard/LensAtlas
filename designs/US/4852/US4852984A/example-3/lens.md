# Camera lens, 11 elements, 100 mm, f/1.4

- lens: US4852984A/example-3
- source: US4852984A
- example: Example 3, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 13.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Telephoto lens of large aperture ratio". It
has 11 elements with spherical surfaces only. The focal length is 100 mm at f/1.4, with a half field
of 13.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.26 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.01 | 8.7 | 1.60311 / 60.7 | element 1 |
| 2 | 2578.31 | 0.16 | air |  |
| 3 | 60.23 | 8.8 | 1.6968 / 55.5 | element 2 |
| 4 | 152.46 | 0.16 | air |  |
| 5 | 40.7 | 9.78 | 1.72 / 50.2 | element 3 |
| 6 | 92.95 | 1.09 | air |  |
| 7 | 120.41 | 1.63 | 1.76182 / 26.6 | element 4 |
| 8 | 28.59 | 9.24 | air |  |
| 9 | 102.31 | 1.63 | 1.6228 / 57 | element 5 |
| 10 | 39.61 | 6.52 | air |  |
| 11 | -97.19 | 1.63 | 1.62374 / 47.1 | element 6 |
| 12 | 108.69 | 5.43 | 1.7552 / 27.5 | element 7 |
| 13 | -445.2 | 18.59 | air |  |
| 14 | -36.34 | 2.17 | 1.72825 / 28.5 | element 8 |
| 15 | -326.06 | 6.52 | 1.7725 / 49.6 | element 9 |
| 16 | -51.63 | 0.22 | air |  |
| 17 | -145.51 | 4.54 | 1.7859 / 44.2 | element 10 |
| 18 | -60.93 | 0.22 | air |  |
| 19 | 63.21 | 6.07 | 1.6968 / 55.5 | element 11 |
| 20 | 2004.59 | 42.221843 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
