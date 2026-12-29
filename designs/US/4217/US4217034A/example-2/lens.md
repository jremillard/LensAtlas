# Camera lens, 8 elements, 100 mm, f/2.5

- lens: US4217034A/example-2
- source: US4217034A
- example: Example 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.5
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Retrofocus type wide angle
photographic lens". It has 8 elements with spherical surfaces only. The focal length is 100 mm at
f/2.5, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.585 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 264.57 | 15.21 | 1.51633 / 64.1 | element 1 |
| 2 | 2056.82 | 0.41 | air |  |
| 3 | 92.9 | 4.97 | 1.51633 / 64.1 | element 2 |
| 4 | 42.1 | 22.37 | air |  |
| 5 | 157.49 | 5.21 | 1.51633 / 64.1 | element 3 |
| 6 | 40.58 | 14.59 | air |  |
| 7 | 125.82 | 33.51 | 1.80518 / 25.8 | element 4 |
| 8 | -315.39 | 11.17 | air |  |
| 9 | 2718.88 | 15.01 | 1.51633 / 64.1 | element 5 |
| 10 | -58.89 | 0.57 | air |  |
| 11 | -109.37 | 10.22 | 1.80518 / 25.4 | element 6 |
| 12 | 138.24 | 11.61 | air |  |
| 13 | -442.94 | 14.05 | 1.51633 / 64.1 | element 7 |
| 14 | -74.18 | 0.41 | air |  |
| 15 | 662.76 | 16.34 | 1.51633 / 64.1 | element 8 |
| 16 | -105.61 | 163.430839 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 163.389 | mm | 0.654 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the fourth and the fifth lens. The middle of the space is
  taken.
