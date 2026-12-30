# Camera lens, 6 elements, 28.919 mm, f/2.88

- lens: US9075222B2/example-2
- source: US9075222B2
- example: Example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.919
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 28.919 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.8764 | 0.81 | 1.688931 / 31.07 | element 1 |
| 2 | 10.9986 | 2.5 | 1.882997 / 40.76 | element 2 |
| 3 | 52.4303 | 2.5 | air |  |
| 4 | infinity | 4 | air | stop |
| 5 | -12.8644 | 1.2 | 1.92286 / 20.88 | element 3 |
| 6 | 18.68 | 4.56 | 1.903658 / 31.32 | element 4 |
| 7 | -11.4424 | 3.6 | air |  |
| 8 | -8.2051 | 1 | 1.622992 / 58.16 | element 5 |
| 9 | -22.7057 | 1.07 | air |  |
| 10 | 39.1563 | 3.8 | 1.903658 / 31.32 | element 6 |
| 11 | -180.3179 | 2.5 | air |  |
| 12 | infinity | 2.8 | 1.55 / 55 |  |
| 13 | infinity | 7.323728 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.919 | mm | 0.116 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
