# Camera lens, 8 elements, 1 mm, f/2

- lens: US4258980A/table-5
- source: US4258980A
- example: Table 5 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Vivitar Corporation from the patent "Retrofocus lens". It has 8 elements with
spherical surfaces only. The focal length is 1 mm at f/2, with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0785 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.384 | 0.201 | 1.542 / 61.1 | element 1 |
| 2 | 13.791 | 0.008 | air |  |
| 3 | 1.354 | 0.082 | 1.697 / 55.5 | element 2 |
| 4 | 0.51 | 0.32 | air |  |
| 5 | 1.449 | 0.061 | 1.487 / 70.4 | element 3 |
| 6 | 0.543 | 0.199 | air |  |
| 7 | 1.042 | 0.225 | 1.705 / 29.5 | element 4 |
| 8 | -6.649 | 0.157 | air |  |
| 9 | -84 | 0.225 | 1.614 / 52.7 | element 5 |
| 10 | -0.743 | 0.062 | air |  |
| 11 | -0.727 | 0.074 | 1.805 / 25.5 | element 6 |
| 12 | 2.171 | 0.066 | air |  |
| 13 | -3.165 | 0.169 | 1.618 / 61.1 | element 7 |
| 14 | -0.721 | 0.008 | air |  |
| 15 | 6.386 | 0.161 | 1.64 / 60.2 | element 8 |
| 16 | -1.353 | 1.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 5 in text.md |
| bf | paraxial focus from the last surface |  | 1.6 | mm | 0.006 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the elements L4 and L5. The middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
