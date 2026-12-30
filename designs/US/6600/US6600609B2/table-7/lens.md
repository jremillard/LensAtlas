# Telephoto lens, 9 elements, 1 mm, f/3

- lens: US6600609B2/table-7
- source: US6600609B2
- example: Table 7, in text.md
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
| 1 | 0.51139 | 0.06001 | 1.78287 / 50.1 | element 1 |
| 2 | 2.40931 | 0.00667 | air |  |
| 3 | 0.23958 | 0.09334 | 1.49845 / 81.6 | element 2 |
| 4 | 0.75431 | 0.02333 | 1.66922 / 32.5 | element 3 |
| 5 | 0.18166 | 0.04 | air |  |
| 6 | 0.30732 | 0.04 | 1.49845 / 81.6 | element 4 |
| 7 | 0.69148 | 0.03334 | air |  |
| 8 | 5.43649 | 0.012 | 1.72233 / 50.8 | element 5 |
| 9 | 0.11616 | 0.04 | 1.75345 / 38.3 | element 6 |
| 10 | 0.28341 | 0.17712 | air |  |
| 11 | 0.91775 | 0.06667 | 1.56433 / 45.3 | element 7 |
| 12 | -0.34185 | 0.01253 | air |  |
| 13 | -0.19603 | 0.03334 | 1.80263 / 32.5 | element 8 |
| 14 | -1.37203 | 0.08001 | 1.80811 / 46.6 | element 9 |
| 15 | -0.25291 | 0.462714 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
