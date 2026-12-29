# Camera lens, 9 elements, 90 mm, f/2.9

- lens: US5831775A/table-2
- source: US5831775A
- example: Table 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90
- f_number: 2.9
- half_field_deg: 13.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Long focal length microlens system". It has 9
elements with spherical surfaces only. The focal length is 90 mm at f/2.9, with a half field of 13.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 10.98 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.1 | 3.7 | 1.6935 / 53.8 | element 1 |
| 2 | -4335.526 | 6.4 | air |  |
| 3 | 28.271 | 4.9 | 1.6968 / 55.6 | element 2 |
| 4 | 73.48 | 0.85 | air |  |
| 5 | 169.43 | 1.7 | 1.64831 / 33.8 | element 3 |
| 6 | 24.242 | 21.96 | air |  |
| 7 | -25.586 | 1.7 | 1.62588 / 35.6 | element 4 |
| 8 | -270 | 6.2 | 1.6935 / 53.8 | element 5 |
| 9 | -34.992 | 0.1 | air |  |
| 10 | 195.639 | 3.7 | 1.6935 / 53.8 | element 6 |
| 11 | -63.146 | 0.9 | air |  |
| 12 | -78.904 | 3 | 1.78472 / 25.8 | element 7 |
| 13 | -46 | 10.9 | air |  |
| 14 | -33.88 | 1.7 | 1.80454 / 39.6 | element 8 |
| 15 | 107.122 | 0.85 | air |  |
| 16 | 92.5 | 4 | 1.76684 / 46.8 | element 9 |
| 17 | -105.185 | 37.47002 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90 | mm | 0.36 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the first and the second group and moves with the second.
