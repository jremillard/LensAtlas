# Camera lens, 12 elements, 490 mm, f/8

- lens: US4149774A/example-1
- source: US4149774A
- example: Example 1, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 490
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements
with spherical surfaces only. The focal length is 490 mm at f/8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 190.495 | 6 | 1.78472 / 25.7 | element 1 |
| 2 | 113.337 | 20 | 1.62041 / 60.3 | element 2 |
| 3 | -1254.7 | 1 | air |  |
| 4 | 154.416 | 10 | 1.62041 / 60.3 | element 3 |
| 5 | 506.725 | 17.21 | air |  |
| 6 | 1013.4 | 3.94 | 1.717 / 47.9 | element 4 |
| 7 | 127.044 | 11.8 | air |  |
| 8 | -304.601 | 3.94 | 1.51633 / 64 | element 5 |
| 9 | 146.785 | 9.85 | 1.68893 / 31.1 | element 6 |
| 10 | 2845.8 | 3.68 | air | stop |
| 11 | -2845.8 | 9.85 | 1.68893 / 31.1 | element 7 |
| 12 | -146.785 | 3.94 | 1.51633 / 64 | element 8 |
| 13 | 304.601 | 11.8 | air |  |
| 14 | -127.044 | 3.94 | 1.717 / 47.9 | element 9 |
| 15 | -1013.4 | 14.09 | air |  |
| 16 | -506.725 | 10 | 1.62041 / 60.3 | element 10 |
| 17 | -154.416 | 1 | air |  |
| 18 | 1254.7 | 20 | 1.62041 / 60.3 | element 11 |
| 19 | -113.337 | 6 | 1.78472 / 25.7 | element 12 |
| 20 | -190.495 | 393.777832 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 490 | mm | 1.96 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 5, 10, 15 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
