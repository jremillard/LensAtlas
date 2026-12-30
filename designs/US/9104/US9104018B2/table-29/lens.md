# Camera lens, 4 elements, 3.6 mm

- lens: US9104018B2/table-29
- source: US9104018B2
- example: Table 29, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: not given
- half_field_deg: 31.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Imaging apparatus having a curved image
surface". It has 4 elements with spherical surfaces only. The focal length is 3.6 mm, with a half
field of 31.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.125 behind surface 3, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 31.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3152 | 0.6287 | 1.79504 / 28.7 | element 1 |
| 2 | 1.2804 | 0.9803 | 1.54814 / 45.9 | element 2 |
| 3 | 15.6214 | 0.25 | air |  |
| 4 | infinity | 0.25 | air | stop |
| 5 | 7.4031 | 1.8338 | 1.72 / 46 | element 3 |
| 6 | -1.5547 | 0.7551 | 1.84681 / 23.6 | element 4 |
| 7 | -3.3021 | 1.4146 | air |  |
| 8 | -3.6328 | 0.009447 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | lens table of Table 29 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
