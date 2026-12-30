# Camera lens, 7 elements, 6.035 mm, f/2.8

- lens: US6320607B1/example-1
- source: US6320607B1
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.035
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Corporation from the patent "Electronic still camera". It has 7 elements
with spherical surfaces only. The focal length is 6.035 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.502 | 0.8 | 1.65844 / 50.9 | element 1 |
| 2 | 7.757 | 1.5 | air |  |
| 3 | 23.343 | 1.7 | 1.80518 / 25.4 | element 2 |
| 4 | -55.611 | 0.2 | air |  |
| 5 | 6.965 | 0.7 | 1.72 / 50.2 | element 3 |
| 6 | 3.436 | 6.06 | air |  |
| 7 | -5.912 | 1.5 | 1.58913 / 61.2 | element 4 |
| 8 | -5.127 | 4.02 | air |  |
| 9 | 100.031 | 0.6 | 1.84666 / 23.8 | element 5 |
| 10 | 6.788 | 2.6 | 1.7725 / 49.6 | element 6 |
| 11 | -12.521 | 0.2 | air |  |
| 12 | 19.019 | 1.4 | 1.7859 / 44.2 | element 7 |
| 13 | -89.125 | 5.31 | air |  |
| 14 | infinity | 1 | 1.52 / 65 |  |
| 15 | infinity | 0 | air |  |
| 16 | infinity | 3.31 | 1.5488 / 67 |  |
| 17 | infinity | 0.2 | air |  |
| 18 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.365517 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.035 | mm | 0.0241 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
