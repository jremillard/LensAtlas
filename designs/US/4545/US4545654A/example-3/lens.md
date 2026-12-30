# Telephoto lens, 8 elements, 100 mm, f/2.9

- lens: US4545654A/example-3
- source: US4545654A
- example: Example 3, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: 3.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Bright telephoto lens". It
has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2.9, with a half field
of 3.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.125 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.304 | 4.117 | 1.54072 / 47.2 | element 1 |
| 2 | -106.482 | 0.246 | air |  |
| 3 | -223.623 | 2.435 | 1.783 / 36.1 | element 2 |
| 4 | 49.623 | 0.812 | air |  |
| 5 | 59.13 | 4.802 | 1.497 / 81.6 | element 3 |
| 6 | -131.704 | 0.385 | air |  |
| 7 | 45.13 | 4.037 | 1.497 / 81.6 | element 4 |
| 8 | 320.435 | 5.127 | air |  |
| 9 | -382.985 | 1.946 | 1.8061 / 40.9 | element 5 |
| 10 | 77.324 | 0.59 | air |  |
| 11 | 86.236 | 2.346 | 1.72151 / 29.2 | element 6 |
| 12 | 696.091 | 12.456 | air |  |
| 13 | 21.973 | 2.535 | 1.54041 / 51 | element 7 |
| 14 | 36.6 | 21.14 | air |  |
| 15 | 18.449 | 1.282 | 1.58913 / 61 | element 8 |
| 16 | 10.554 | 30.966303 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 30.966 | mm | 0.124 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The back focus is the printed overall length 95.222 less the sum of the thicknesses, 64.256.
