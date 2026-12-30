# Camera lens, 3 elements, 30.5 mm, f/2

- lens: US4322137A/lens-table-1
- source: US4322137A
- example: Lens table 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.5
- f_number: 2
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Fundus observation and photographing optical
system". It has 3 elements with spherical surfaces only. The focal length is 30.5 mm at f/2, with a
half field of 22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 380 | 14 | 1.62041 / 60.3 | element 1 |
| 2 | -38 | 0.5 | air |  |
| 3 | 33.8 | 32.6 | 1.62041 / 60.3 | element 2 |
| 4 | -30 | 2 | 1.7552 / 27.5 | element 3 |
| 5 | 98.5 | 6.713282 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.5 | mm | 0.122 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
