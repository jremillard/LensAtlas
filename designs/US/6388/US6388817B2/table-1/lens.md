# Laser scanning lens, 3 elements, 100 mm

- lens: US6388817B2/table-1
- source: US6388817B2
- example: Table 1, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A laser scanning lens by Fuji Photo Optical Co., Ltd. from the patent "F-theta lens". It has 3
elements with spherical surfaces only. The focal length is 100 mm, with a half field of 31.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.434 | 1.65844 / 50.8 | element 1 |
| 2 | 137.9 | 6.248 | air |  |
| 3 | 190.641 | 11.017 | 1.5168 / 64.2 | element 2 |
| 4 | -24.816 | 2.966 | 1.80518 / 25.5 | element 3 |
| 5 | -35.639 | 106.761167 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
