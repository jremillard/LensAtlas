# Camera lens, 11 elements, 100 mm

- lens: US4152050A/lens-table-1
- source: US4152050A
- example: Lens table 1, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 20.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Company Limited from the patent "Shift lens system". It has 11
elements with spherical surfaces only. The focal length is 100 mm, with a half field of 20.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 20.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 194.884 | 28.562 | 1.618 / 63.38 | element 1 |
| 2 | 383.204 | 0.408 | air |  |
| 3 | 122.152 | 6.121 | 1.79952 / 42.24 | element 2 |
| 4 | 66.095 | 36.968 | air |  |
| 5 | 188.309 | 4.896 | 1.79952 / 42.24 | element 3 |
| 6 | 80.086 | 19.504 | air |  |
| 7 | 3344.88 | 12.241 | 1.744 / 44.78 | element 4 |
| 8 | -537.227 | 0.408 | air |  |
| 9 | 97.621 | 4.896 | 1.6516 / 58.67 | element 5 |
| 10 | 52.645 | 21.177 | air |  |
| 11 | 129.087 | 4.08 | 1.734 / 51.52 | element 6 |
| 12 | 54.046 | 53.738 | 1.64769 / 33.8 | element 7 |
| 13 | -88.815 | 7.589 | air |  |
| 14 | -210.541 | 42.925 | 1.717 / 47.94 | element 8 |
| 15 | -59.557 | 0.404 | air |  |
| 16 | -59.253 | 6.12 | 1.80518 / 25.43 | element 9 |
| 17 | 283.197 | 7.222 | air |  |
| 18 | -195.391 | 12.241 | 1.589 / 48.61 | element 10 |
| 19 | -72.395 | 0.408 | air |  |
| 20 | 2662.984 | 14.281 | 1.58913 / 61.11 | element 11 |
| 21 | -154.893 | 197.503046 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Misprints corrected: the radius of surface 15 is printed as 59.557 and taken as -59.557 and the
  radius of surface 21 is printed as 154.893 and taken as -154.893. As printed, the focal length
  does not follow from the table. A program tried every single wrong digit, lost sign and shifted
  decimal point and pairs of them. This is the change that gives the printed focal length and the
  sharpest picture.
