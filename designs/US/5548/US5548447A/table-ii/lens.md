# Telephoto lens, 7 elements, 100 mm, f/4

- lens: US5548447A/table-ii
- source: US5548447A
- example: Table II, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 29.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fuji Photo Optical Co., Ltd. from the patent "Photographic lens system". It has
7 elements with spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 29.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.778 | 3.67 | 1.805 / 47.5 | element 1 |
| 2 | 36.724 | 0.16 | air |  |
| 3 | 29.214 | 3.53 | 1.805 / 47.5 | element 2 |
| 4 | 39.889 | 0.94 | air |  |
| 5 | 66.674 | 1.64 | 1.67378 / 31.87 | element 3 |
| 6 | 22.917 | 2.81 | air |  |
| 7 | 53.348 | 4.09 | 1.805 / 47.5 | element 4 |
| 8 | 150.231 | 10.85 | air |  |
| 9 | -53.837 | 4.84 | 1.805 / 47.5 | element 5 |
| 10 | -26.648 | 0.34 | air |  |
| 11 | -24.167 | 4.09 | 1.65308 / 33.35 | element 6 |
| 12 | 17746.117 | 0 | air |  |
| 13 | 17746.117 | 6.32 | 1.805 / 35.12 | element 7 |
| 14 | -56.502 | 72.944225 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table II in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Misprint corrected: the radius of surface 11 is printed as 24.167 and taken as -24.167. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
- Stop: the text puts it between the front and the rear lens group, but does not print the distance.
