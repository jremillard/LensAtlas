# Camera lens, 4 elements, 13 mm, f/4

- lens: US6741760B2/table-1
- source: US6741760B2
- example: Table 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.2336

## Description

A camera lens by Minaltacco., Ltd. from the patent "Image sensing apparatus which intentionally
retains longitudinal chromatic aberration". It has 4 elements with spherical surfaces only. The
focal length is 13 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 59.87 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.1202 | 3 | 1.7495 / 50 | element 1 |
| 2 | 138.2707 | 2.77 | air |  |
| 3 | -4.7229 | 0.85 | 1.7985 / 22.6 | element 2 |
| 4 | 10.302 | 0.87 | air |  |
| 5 | -16.7095 | 1.34 | 1.85 / 40.04 | element 3 |
| 6 | -6.5391 | 1.36 | air |  |
| 7 | 12.2037 | 1.96 | 1.85 / 40.04 | element 4 |
| 8 | -35.5971 | 1.8 | air |  |
| 9 | infinity | 1.6 | 1.5168 / 64.2 |  |
| 10 | infinity | 4.347731 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13 | mm | 0.5 | printed | lens table of Table 1 in text.md |
| m | magnification | object at 59.87 mm | -0.2336 |  | 0.0014 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The magnification is printed with this object distance, called the conjugate distance. The text
  also prints a paraxial back focal length of 4.32 mm at the e line. The table with its indexes for
  the d line gives 4.35 mm.
