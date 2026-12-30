# Camera lens, 7 elements, 1.09 mm, f/9.19

- lens: US10082642B2/example-3
- source: US10082642B2
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.09
- f_number: 9.19
- half_field_deg: 99.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 1.09 mm at f/9.19, with a half field of
99.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 99.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.6177 | 0.3006 | 1.43875 / 94.66 | element 1 |
| 2 | 0.7505 | 0.4438 | air |  |
| 3 | -2.8257 | 0.2 | 2.001 / 29.13 | element 2 |
| 4 | 0.9667 | 0.2745 | air |  |
| 5 | 1.0667 | 0.8659 | 1.95375 / 32.32 | element 3 |
| 6 | 0.5 | 0.635 | 1.72151 / 29.23 | element 4 |
| 7 | -2.3753 | 0.05 | air |  |
| 8 | infinity | 0.0855 | air | stop |
| 9 | 1.1679 | 0.8487 | 1.43875 / 94.66 | element 5 |
| 10 | -1.0925 | 0.2 | air |  |
| 11 | -4.8806 | 0.4 | 1.48749 / 70.24 | element 6 |
| 12 | -0.6721 | 0.2 | 2.001 / 29.13 | element 7 |
| 13 | -1.5904 | 0.2 | air |  |
| 14 | infinity | 1.5 | 1.5592 / 53.92 |  |
| 15 | infinity | 1.5 | 1.5592 / 53.92 |  |
| 16 | infinity | 0.3 | 1.51633 / 64.05 |  |
| 17 | infinity | -0.044194 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.09 | mm | 0.0096 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 1.095 mm and the patent prints 1.09. The cause is not known; real
  rays focus sharply at the printed image plane. The tolerance of the expected value is wide enough
  for this.
- The F-number and the field were added in the second check from the text of the patent.
