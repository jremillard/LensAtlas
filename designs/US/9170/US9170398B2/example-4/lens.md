# Camera lens, 7 elements, 16 mm, f/1.43

- lens: US9170398B2/example-4
- source: US9170398B2
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16
- f_number: 1.43
- half_field_deg: 18.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens system and imaging system
including the same". It has 7 elements with spherical surfaces only. The focal length is 16 mm at
f/1.43, with a half field of 18.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.328 | 2.58 | 1.7432 / 49.34 | element 1 |
| 2 | 212.1 | 0.3 | air |  |
| 3 | 10.726 | 2.62 | 1.54814 / 45.78 | element 2 |
| 4 | 6.15 | 2 | air |  |
| 5 | infinity | 3.05 | air |  |
| 6 | infinity | 2.77 | air |  |
| 7 | -6.813 | 2.63 | 1.74077 / 27.79 | element 3 |
| 8 | -1775.627 | 3.5 | 1.7725 / 49.6 | element 4 |
| 9 | -10.583 | 0.3 | air |  |
| 10 | 77.633 | 3.45 | 1.7725 / 49.6 | element 5 |
| 11 | -22.816 | 0.3 | air |  |
| 12 | 20.494 | 2.25 | 1.84666 / 23.78 | element 6 |
| 13 | 11.304 | 1.27 | air |  |
| 14 | 13.022 | 3.53 | 1.7432 / 49.34 | element 7 |
| 15 | 200.52 | 9.74 | air |  |
| 16 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.501217 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent says only that it lies between the two groups. The table has two plane surfaces
  there, 5 and 6. Surface 6 is taken: in examples 1, 3 and 4 the stop then lies at the same
  distance, 2.77 mm, before the second group. No expected value depends on it.
