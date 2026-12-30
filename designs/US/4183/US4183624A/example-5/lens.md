# Eyepiece, 6 elements, 50 mm, f/0.61

- lens: US4183624A/example-5
- source: US4183624A
- example: Example 5, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 0.61
- half_field_deg: 29.5
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Pilkington P. E. Limited from the patent "Lenses". It has 6 elements with spherical
surfaces only. The focal length is 50 mm at f/0.61, with a half field of 29.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.8 | 15.55 | 1.6204 / 60.3 | element 1 |
| 2 | -413.25 | 17.46 | air |  |
| 3 | -50.82 | 5.4 | 1.6535 / 33.5 | element 2 |
| 4 | -73.18 | 0.22 | air |  |
| 5 | 77.1 | 4.05 | 1.7484 / 27.7 | element 3 |
| 6 | 39.05 | 34.31 | 1.6204 / 60.3 | element 4 |
| 7 | -144.89 | 0.25 | air |  |
| 8 | 124.91 | 11.6 | 1.744 / 44.8 | element 5 |
| 9 | -178.11 | 0.25 | air |  |
| 10 | 54.77 | 13.99 | 1.8503 / 32.2 | element 6 |
| 11 | 48.99 | 17.00088 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A magnifier for both eyes at once (biocular). The table prints F/0.61 and a field of view of 59
  degrees.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
