# Camera lens, 6 elements, 50 mm, f/3.5

- lens: US4871238A/example-2
- source: US4871238A
- example: Example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 3.5
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic optical device with variable
magnification". It has 6 elements with spherical surfaces only. The focal length is 50 mm at f/3.5,
with a half field of 23.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.95 | 4.33 | 1.7725 / 49.6 | element 1 |
| 2 | 66.13 | 2.91 | air |  |
| 3 | -465.96 | 3.01 | 1.69895 / 30.1 | element 2 |
| 4 | 19.33 | 5.62 | air |  |
| 5 | 72.87 | 3.37 | 1.883 / 40.8 | element 3 |
| 6 | -112.9 | 1.62 | air |  |
| 7 | 30.05 | 2.47 | 1.883 / 40.8 | element 4 |
| 8 | 302.09 | 1.64 | air |  |
| 9 | -42.11 | 1.67 | 1.5927 / 35.3 | element 5 |
| 10 | 27.27 | 1.33 | air |  |
| 11 | -44.33 | 1.52 | 1.6935 / 53.2 | element 6 |
| 12 | -21.65 | 31.974876 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- The master unit alone: focal length 80, F/5.6, half field 15.1 degrees.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- This is the master lens unit, surfaces 1 to 6, with the first auxiliary unit behind it.
