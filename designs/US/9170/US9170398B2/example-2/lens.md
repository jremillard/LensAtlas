# Camera lens, 7 elements, 16 mm, f/1.42

- lens: US9170398B2/example-2
- source: US9170398B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16
- f_number: 1.42
- half_field_deg: 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens system and imaging system
including the same". It has 7 elements with spherical surfaces only. The focal length is 16 mm at
f/1.42, with a half field of 18.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.067 | 3.09 | 1.71299 / 53.87 | element 1 |
| 2 | 608.813 | 0.3 | air |  |
| 3 | 11.324 | 2.9 | 1.48749 / 70.24 | element 2 |
| 4 | 6.283 | 3.49 | air |  |
| 5 | infinity | 1.87 | air |  |
| 6 | infinity | 2.13 | air |  |
| 7 | -7.012 | 2.99 | 1.72825 / 28.46 | element 3 |
| 8 | 39.275 | 3.82 | 1.71299 / 53.87 | element 4 |
| 9 | -11.486 | 0.3 | air |  |
| 10 | 69.755 | 2.43 | 1.8061 / 40.93 | element 5 |
| 11 | -22.568 | 0.3 | air |  |
| 12 | 21.372 | 3.44 | 1.84666 / 23.78 | element 6 |
| 13 | 11.212 | 1.3 | air |  |
| 14 | 13.24 | 3.29 | 1.71299 / 53.87 | element 7 |
| 15 | -239.367 | 9.73 | air |  |
| 16 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.49846 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent says only that it lies between the two groups. The table has two plane surfaces
  there, 5 and 6. Surface 6 is taken: in examples 1, 3 and 4 the stop then lies at the same
  distance, 2.77 mm, before the second group. No expected value depends on it.
