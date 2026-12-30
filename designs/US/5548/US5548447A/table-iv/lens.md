# Telephoto lens, 7 elements, 100 mm, f/4

- lens: US5548447A/table-iv
- source: US5548447A
- example: Table IV, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 29.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fuji Photo Optical Co., Ltd. from the patent "Photographic lens system". It has
7 elements with spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 29.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.606 | 3.63 | 1.80499 / 47.54 | element 1 |
| 2 | 44.872 | 0.06 | air |  |
| 3 | 28.543 | 4.84 | 1.80499 / 47.54 | element 2 |
| 4 | 32.756 | 1.53 | air |  |
| 5 | 84.203 | 1.62 | 1.6918 / 30.59 | element 3 |
| 6 | 23.258 | 1.98 | air |  |
| 7 | 45.6 | 4.05 | 1.805 / 47.47 | element 4 |
| 8 | 143.79 | 10.39 | air |  |
| 9 | -80.291 | 2.59 | 1.80502 / 47.5 | element 5 |
| 10 | -79.457 | 0.7 | air |  |
| 11 | -46.565 | 1.7 | 1.59954 / 38.04 | element 6 |
| 12 | 207.691 | 0 | air |  |
| 13 | 207.691 | 5.58 | 1.80508 / 47.5 | element 7 |
| 14 | -47.623 | 74.957838 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table IV in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Misprints corrected: the radius of surface 13 is printed as -207.691 and taken as 207.691 and the
  radius of surface 14 is printed as 47.623 and taken as -47.623. As printed, the focal length does
  not follow from the table. A program tried every single wrong digit, lost sign and shifted decimal
  point and pairs of them. This is the change that gives the printed focal length and the sharpest
  picture.
- Stop: the text puts it between the front and the rear lens group, but does not print the distance.
