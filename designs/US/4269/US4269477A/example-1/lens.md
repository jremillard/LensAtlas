# Camera lens, 6 elements, 1 mm, f/9

- lens: US4269477A/example-1
- source: US4269477A
- example: Example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 9
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Symmetrical objective". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/9, with a half field of
36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.0459 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1592 | 0.034 | 1.62299 / 58.2 | element 1 |
| 2 | 0.2373 | 0.0055 | air |  |
| 3 | 0.2539 | 0.0129 | 1.58144 / 40.7 | element 2 |
| 4 | 0.1361 | 0.0166 | air |  |
| 5 | 0.2748 | 0.0122 | 1.58913 / 61.1 | element 3 |
| 6 | 0.4554 | 0.0918 | air |  |
| 7 | -0.4554 | 0.0122 | 1.58913 / 61.1 | element 4 |
| 8 | -0.2748 | 0.0166 | air |  |
| 9 | -0.1361 | 0.0129 | 1.58144 / 40.7 | element 5 |
| 10 | -0.2539 | 0.0055 | air |  |
| 11 | -0.2373 | 0.034 | 1.62299 / 58.2 | element 6 |
| 12 | -0.1592 | 0.866675 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the two symmetrical halves. The middle of the space is
  taken.
