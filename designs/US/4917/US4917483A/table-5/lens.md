# Laser scanning lens, 4 elements, 100 mm

- lens: US4917483A/table-5
- source: US4917483A
- example: Table 5, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 29
- wavelength_um: 0.78
- reading: program

## Description

A laser scanning lens by Minolta Camera Kabushiki Kaisha from the patent "F.theta lens system with
variable focal length". It has 4 elements with spherical surfaces only. The focal length is 100 mm,
with a half field of 29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.78 um.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 29.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.799 | 1.43 | 1.73 | element 1 |
| 2 | -22.502 | 0.24 | air |  |
| 3 | -31.291 | 1.67 | 1.71045 | element 2 |
| 4 | -92.356 | 1.19 | air |  |
| 5 | -61.249 | 3.57 | 1.48457 | element 3 |
| 6 | -16.186 | 2.14 | air |  |
| 7 | -3661.9 | 4.31 | 1.61 | element 4 |
| 8 | -34.174 | 135.29223 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 4 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
