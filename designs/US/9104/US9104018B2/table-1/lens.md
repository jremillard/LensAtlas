# Wide-angle lens, 4 elements, 3.6 mm, f/1.2

- lens: US9104018B2/table-1
- source: US9104018B2
- example: Table 1, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 1.2
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Imaging apparatus having a curved image
surface". It has 4 elements with spherical surfaces only. The focal length is 3.6 mm at f/1.2, with
a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1178 | 2.2559 | 1.902 / 25.1 | element 1 |
| 2 | 1.0248 | 0.8652 | 1.850259 / 32.3 | element 2 |
| 3 | infinity | 1.023 | 1.850259 / 32.3 | element 3 |
| 4 | -1.1111 | 2.0263 | 1.92286 / 18.9 | element 4 |
| 5 | -2.9693 | 0.5323 | air |  |
| 6 | -3.5534 | 0.017684 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
