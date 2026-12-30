# Viewfinder, 4 elements, 27.23 mm

- lens: US5034763A/embodiment-7
- source: US5034763A
- example: Embodiment 7, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.23
- f_number: not given
- half_field_deg: 24.7
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Viewfinder optical system". It has 4
elements with spherical surfaces only. The focal length is 27.23 mm, with a half field of 24.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 24.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.4951 | 40.4968 | 1.49216 / 57.5 | element 1 |
| 2 | infinity | 2.1768 | air |  |
| 3 | 41.6086 | 2.5 | 1.49216 / 57.5 | element 2 |
| 4 | -34.5911 | 0.5 | air |  |
| 5 | 12.6596 | 1.5 | 1.49216 / 57.5 | element 3 |
| 6 | 19.1291 | 0.2 | air |  |
| 7 | 9.0269 | 2 | 1.49216 / 57.5 | element 4 |
| 8 | 7.297 | 13.163247 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.23 | mm | 0.109 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
