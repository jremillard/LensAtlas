# Telephoto lens, 7 elements, 100 mm, f/2.88

- lens: US5548447A/table-v
- source: US5548447A
- example: Table V, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.88
- half_field_deg: 29.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fuji Photo Optical Co., Ltd. from the patent "Photographic lens system". It has
7 elements with spherical surfaces only. The focal length is 100 mm at f/2.88, with a half field of 29.6 degrees.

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
| 1 | 33.113 | 6.8 | 1.7859 / 44.19 | element 1 |
| 2 | 60.003 | 0.24 | air |  |
| 3 | 30.331 | 4.56 | 1.79952 / 42.24 | element 2 |
| 4 | 37.438 | 0.81 | air |  |
| 5 | 50.937 | 1.62 | 1.80518 / 25.43 | element 3 |
| 6 | 22.221 | 2.85 | air |  |
| 7 | 59.388 | 3.12 | 1.834 / 37.17 | element 4 |
| 8 | 105.516 | 13.35 | air |  |
| 9 | -90.463 | 8.6 | 1.834 / 37.17 | element 5 |
| 10 | -51.233 | 2.09 | air |  |
| 11 | -28.663 | 4.41 | 1.71736 / 29.51 | element 6 |
| 12 | 1164.4 | 0 | air |  |
| 13 | 1164.4 | 9.73 | 1.834 / 37.17 | element 7 |
| 14 | -40.562 | 62.627126 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table V in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Misprint corrected: the radius of surface 13 is printed as -1164.4 and taken as 1164.4. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
- Stop: the text puts it between the front and the rear lens group, but does not print the distance.
