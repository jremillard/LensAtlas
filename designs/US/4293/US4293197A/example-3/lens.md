# Camera lens, 8 elements, 100 mm, f/4

- lens: US4293197A/example-3
- source: US4293197A
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens with small
telephoto ratio". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/4,
with a half field of 4.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.87 | 3.79 | 1.497 / 81.3 | element 1 |
| 2 | -336.14 | 0.03 | air |  |
| 3 | 25.35 | 2.77 | 1.497 / 81.3 | element 2 |
| 4 | 123.26 | 2.07 | air |  |
| 5 | -595.13 | 1.68 | 1.8061 / 40.9 | element 3 |
| 6 | 24.55 | 0.03 | air |  |
| 7 | 14.33 | 3.56 | 1.497 / 81.3 | element 4 |
| 8 | 54.26 | 15.05 | air |  |
| 9 | -14.66 | 1.05 | 1.7725 / 49.6 | element 5 |
| 10 | 8.14 | 0 | air |  |
| 11 | 8.14 | 1.8 | 1.58144 / 40.7 | element 6 |
| 12 | -27.32 | 11.48 | air |  |
| 13 | -13.33 | 0.69 | 1.816 / 46.6 | element 7 |
| 14 | -381.73 | 0.59 | air |  |
| 15 | 45.68 | 1.6 | 1.71736 / 29.5 | element 8 |
| 16 | -21.49 | 13.157075 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
