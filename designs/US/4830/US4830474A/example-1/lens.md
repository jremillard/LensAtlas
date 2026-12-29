# Camera lens, 7 elements, 36 mm, f/2.8

- lens: US4830474A/example-1
- source: US4830474A
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 2.8
- half_field_deg: 30.98
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system". It
has 7 elements with spherical surfaces only. The focal length is 36 mm at f/2.8, with a half field
of 30.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.975 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.36 | 3.27 | 1.7725 / 49.6 | element 1 |
| 2 | 125.92 | 0.83 | air |  |
| 3 | -62.98 | 1.31 | 1.62588 / 35.7 | element 2 |
| 4 | 20.63 | 1.94 | air |  |
| 5 | -40.78 | 1.43 | 1.57099 / 50.8 | element 3 |
| 6 | 84.88 | 2.35 | 1.7725 / 49.6 | element 4 |
| 7 | -27.19 | 1.77 | air |  |
| 8 | infinity | 2.2 | air | stop |
| 9 | 19.99 | 2.35 | 1.834 / 37.2 | element 5 |
| 10 | -102.15 | 0.63 | air |  |
| 11 | -27.45 | 1.47 | 1.71736 / 29.5 | element 6 |
| 12 | 21.62 | 1.64 | air |  |
| 13 | -31.01 | 2.75 | 1.6935 / 50.3 | element 7 |
| 14 | -15.26 | 26.73624 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
