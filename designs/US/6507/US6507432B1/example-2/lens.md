# Infrared lens, 3 elements, 100 mm

- lens: US6507432B1/example-2
- source: US6507432B1
- example: Example 2, in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 10
- reading: program

## Description

An infrared lens by Fuji Photo Optical Co., Ltd. from the patent "Bright wide-angle infrared lens".
It has 3 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 10 um (assumed, the table does not give one).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.34 | 27.12 | 4.00318 | element 1 |
| 2 | 199.77 | 6.24 | air |  |
| 3 | 135.51 | 12 | 4.00318 | element 2 |
| 4 | 66.483 | 68.82 | air |  |
| 5 | 91.599 | 14.58 | 4.00318 | element 3 |
| 6 | 178.7 | 21.62 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
