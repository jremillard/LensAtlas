# Camera lens, 7 elements, 35 mm, f/2.8

- lens: US4871238A/example-1
- source: US4871238A
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic optical device with variable
magnification". It has 7 elements with spherical surfaces only. The focal length is 35 mm at f/2.8,
with a half field of 31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.59 | 3.01 | 1.7725 / 49.6 | element 1 |
| 2 | 265.88 | 2.34 | air |  |
| 3 | -56.66 | 2 | 1.6668 / 33 | element 2 |
| 4 | 22.24 | 2.81 | air |  |
| 5 | -74.32 | 1.44 | 1.58144 / 40.7 | element 3 |
| 6 | 7125 | 2.48 | 1.816 / 46.6 | element 4 |
| 7 | -30.58 | 1.49 | air |  |
| 8 | 21.09 | 2.27 | 1.883 / 40.8 | element 5 |
| 9 | 365.65 | 1.12 | air |  |
| 10 | -23.79 | 1 | 1.5927 / 35.3 | element 6 |
| 11 | 21.55 | 1.15 | air |  |
| 12 | -33.73 | 2.88 | 1.6935 / 53.2 | element 7 |
| 13 | -14.82 | 24.601877 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- The master unit alone: focal length 70, F/5.6, half field 17.2 degrees.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- This is the master lens unit, surfaces 1 to 7, with the first auxiliary unit behind it.
