# Camera lens, 3 elements, 29.87 mm, f/7

- lens: US5295020A/table-1
- source: US5295020A
- example: Table 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 29.87
- f_number: 7
- half_field_deg: not given
- magnification: -0.112
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Lens assembling structure". It
has 3 elements with spherical surfaces only. The focal length is 29.87 mm at f/7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 294.208 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.19 | 3.8 | 1.49186 / 57.4 | element 1 |
| 2 | 12.181 | 0.75 | air |  |
| 3 | -14.5 | 1.8 | 1.58547 / 29.9 | element 2 |
| 4 | 9.471 | 0.37 | air |  |
| 5 | 14.4 | 1.19 | 1.883 / 40.8 | element 3 |
| 6 | -18.98 | 28.77 | air |  |
| 7 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 8 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.87 | mm | 0.119 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.112, like the distance of the
  image.
