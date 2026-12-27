# Camera lens, 3 elements, 1 mm

- lens: US8351137B2/table-3
- source: US8351137B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Himax Technologies Limited from the patent "Micro-lens module". It has 3 elements
with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.543 | 0.062 | 1.52 / 40 | element 1 |
| 2 | infinity | 0.113 | 1.5 / 70 |  |
| 3 | infinity | 0.252 | air | stop |
| 4 | -0.559 | 0.218 | 1.52 / 40 | element 2 |
| 5 | -0.412 | 0.037 | air |  |
| 6 | 1.058 | 0.268 | 1.52 / 40 | element 3 |
| 7 | 0.419 | 0.32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
