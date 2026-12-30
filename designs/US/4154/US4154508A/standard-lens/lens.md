# Camera lens, 6 elements, 51.6 mm, f/2

- lens: US4154508A/standard-lens
- source: US4154508A
- example: The standard lens of Embodiments 1 and 3 to 12, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 2
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Rear conversion lens". It has 6 elements with
spherical surfaces only. The focal length is 51.6 mm at f/2, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.011 | 3.41 | 1.62299 / 58.1 | element 1 |
| 2 | 114.87 | 0.11 | air |  |
| 3 | 22.46 | 4.55 | 1.6779 / 55.5 | element 2 |
| 4 | 81.84 | 1.84 | air |  |
| 5 | 102.18 | 1.98 | 1.62588 / 35.6 | element 3 |
| 6 | 14.954 | 9.4 | air |  |
| 7 | -16.1 | 1.18 | 1.62606 / 39.1 | element 4 |
| 8 | 69.04 | 5.91 | 1.63854 / 55.5 | element 5 |
| 9 | -21.13 | 0.11 | air |  |
| 10 | 114.52 | 3.33 | 1.63854 / 55.5 | element 6 |
| 11 | -43.546 | 37.457907 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | table of the standard lens in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The rear conversion lenses of the patent are attached behind this lens. They are printed in
  text.md and are not in this file.
