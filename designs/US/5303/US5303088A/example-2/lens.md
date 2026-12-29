# Camera lens, 7 elements, 86.86 mm, f/4.5

- lens: US5303088A/example-2
- source: US5303088A
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 86.86
- f_number: 4.5
- half_field_deg: 29.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type lens". It has 7 elements
with spherical surfaces only. The focal length is 86.86 mm at f/4.5, with a half field of 29.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.374 | 4 | 1.51633 / 64.2 | element 1 |
| 2 | 51.029 | 22.13 | air |  |
| 3 | 98.541 | 8.27 | 1.69895 / 30.1 | element 2 |
| 4 | -348.481 | 2 | air |  |
| 5 | 191.806 | 2.7 | 1.62299 / 58.2 | element 3 |
| 6 | 32.121 | 33 | air |  |
| 7 | infinity | 25.04 | air | stop |
| 8 | 50.95 | 5 | 1.51633 / 64.2 | element 4 |
| 9 | 72.836 | 13.54 | air |  |
| 10 | -165.046 | 2.3 | 1.834 / 37.2 | element 5 |
| 11 | 65 | 10.59 | 1.51633 / 64.2 | element 6 |
| 12 | -59.089 | 0.2 | air |  |
| 13 | 246.76 | 7.31 | 1.51633 / 64.2 | element 7 |
| 14 | -73.89 | 185.752156 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.86 | mm | 0.347 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
