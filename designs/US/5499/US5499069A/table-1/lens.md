# Camera lens, 10 elements, 18.4 mm, f/5.33

- lens: US5499069A/table-1
- source: US5499069A
- example: Table 1, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.4
- f_number: 5.33
- half_field_deg: 22.71
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Eastman Kodak Company from the patent "Camera system and an optical adapter to
reduce image format size". It has 10 elements with spherical surfaces only. The focal length is 18.4
mm at f/5.33, with a half field of 22.71 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.523 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.71 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.7438 | 3.485 | 1.744 / 44.7 | element 1 |
| 2 | -23.9369 | 1.637 | air |  |
| 3 | -6.722 | 3.485 | 1.755 / 52.3 | element 2 |
| 4 | 17.3937 | 2.973 | 1.755 / 27.6 | element 3 |
| 5 | -318.046 | 1.553 | air |  |
| 6 | 2127.88 | 5.376 | 1.603 / 60.6 | element 4 |
| 7 | -13.9956 | 14.67 | air |  |
| 8 | -57.9599 | 8 | 1.678 / 55.2 | element 5 |
| 9 | -16.0838 | 2.5 | 1.805 / 25.4 | element 6 |
| 10 | 123.972 | 7.287 | 1.786 / 44.2 | element 7 |
| 11 | -42.9968 | 0.55 | air |  |
| 12 | -275.185 | 4.9 | 1.575 / 41.5 | element 8 |
| 13 | -65.1231 | 0.11 | air |  |
| 14 | 131.656 | 5.378 | 1.575 / 41.5 | element 9 |
| 15 | -140.51 | 0.5 | air |  |
| 16 | 52.9247 | 5.214 | 1.575 / 41.5 | element 10 |
| 17 | 510.56 | 44.18402 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.4 | mm | 0.0736 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 44.21 | mm | 0.177 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints an object distance of 44.48 and an image distance of 35.
