# Camera lens, 6 elements, 28.803 mm, f/2.88

- lens: US9075222B2/example-4-lens-table-4
- source: US9075222B2
- example: Example 4 lens table 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.803
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 28.803 mm at f/2.88.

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
| 1 | 16.8064 | 0.81 | 1.688931 / 31.07 | element 1 |
| 2 | 7.1745 | 4 | 1.882997 / 40.76 | element 2 |
| 3 | 28.8045 | 2.5 | air |  |
| 4 | infinity | 4 | air | stop |
| 5 | -9.7455 | 0.81 | 1.84666 / 23.78 | element 3 |
| 6 | 28.7151 | 4.2 | 1.903658 / 31.32 | element 4 |
| 7 | -12.0227 | 2.7 | air |  |
| 8 | -7.6415 | 1 | 1.622992 / 58.16 | element 5 |
| 9 | -12.6468 | 1.06 | air |  |
| 10 | 40.1368 | 4.6 | 1.712995 / 53.87 | element 6 |
| 11 | -61.2506 | 2.5 | air |  |
| 12 | infinity | 2.8 | 1.55 / 55 |  |
| 13 | infinity | 6.537532 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.803 | mm | 0.115 | printed | lens table of Example 4 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
