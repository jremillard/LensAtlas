# Telephoto lens, 9 elements, 1 mm, f/3

- lens: US6600609B2/table-6
- source: US6600609B2
- example: Table 6, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 6.55
- wavelength_um: 0.4358
- reading: program

## Description

A telephoto lens by Fuji Photo Film Optical Co., Ltd. from the patent "Inner-focus-type lens". It
has 9 elements with spherical surfaces only. The focal length is 1 mm at f/3, with a half field of
6.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.47936 | 0.06913 | 1.79982 / 48.4 | element 1 |
| 2 | 1.026 | 0.00133 | air |  |
| 3 | 0.31759 | 0.09334 | 1.73243 / 55 | element 2 |
| 4 | 0.53385 | 0.02333 | 1.80757 / 25 | element 3 |
| 5 | 0.21528 | 0.04257 | air |  |
| 6 | 0.33471 | 0.06667 | 1.56155 / 62.7 | element 4 |
| 7 | 1.63423 | 0.03939 | air |  |
| 8 | 6.40146 | 0.014 | 1.59143 / 61.2 | element 5 |
| 9 | 0.14435 | 0.0458 | 1.62409 / 36.3 | element 6 |
| 10 | 0.25343 | 0.20772 | air |  |
| 11 | 2.13582 | 0.06667 | 1.56433 / 45.3 | element 7 |
| 12 | -0.30838 | 0.03527 | air |  |
| 13 | -0.19677 | 0.03334 | 1.76894 / 32.6 | element 8 |
| 14 | -29.6051 | 0.08 | 1.80403 / 47.2 | element 9 |
| 15 | -0.25649 | 0.40001 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
