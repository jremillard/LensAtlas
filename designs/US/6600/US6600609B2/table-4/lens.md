# Telephoto lens, 9 elements, 1 mm, f/3

- lens: US6600609B2/table-4
- source: US6600609B2
- example: Table 4, in text.md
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
| 1 | 0.41208 | 0.06629 | 1.77621 / 49.6 | element 1 |
| 2 | 2.07738 | 0.00133 | air |  |
| 3 | 0.29562 | 0.05582 | 1.49845 / 81.6 | element 2 |
| 4 | 0.78497 | 0.01749 | air |  |
| 5 | 1.45773 | 0.0229 | 1.69416 / 31.2 | element 3 |
| 6 | 0.2221 | 0.02216 | air |  |
| 7 | 0.37232 | 0.03333 | 1.49845 / 81.6 | element 4 |
| 8 | 3.88883 | 0.03333 | air |  |
| 9 | 13.44195 | 0.012 | 1.6738 / 57.2 | element 5 |
| 10 | 0.16667 | 0.02667 | 1.83932 / 37.2 | element 6 |
| 11 | 0.25987 | 0.2439 | air |  |
| 12 | 0.90412 | 0.04 | 1.56433 / 45.3 | element 7 |
| 13 | -0.46216 | 0.03862 | air |  |
| 14 | -0.21283 | 0.01333 | 1.72538 / 34.7 | element 8 |
| 15 | -1.06614 | 0.00667 | air |  |
| 16 | -0.77423 | 0.06443 | 1.77621 / 49.6 | element 9 |
| 17 | -0.24987 | 0.461332 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
