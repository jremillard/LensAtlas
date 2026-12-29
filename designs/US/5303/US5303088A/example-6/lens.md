# Camera lens, 8 elements, 90.5 mm, f/4.5

- lens: US5303088A/example-6
- source: US5303088A
- example: Example 6, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90.5
- f_number: 4.5
- half_field_deg: 28.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type lens". It has 8 elements
with spherical surfaces only. The focal length is 90.5 mm at f/4.5, with a half field of 28.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.405 | 5.87 | 1.51633 / 64.2 | element 1 |
| 2 | 1634.497 | 0.2 | air |  |
| 3 | 77.01 | 3 | 1.60311 / 60.7 | element 2 |
| 4 | 28.269 | 15.9 | air |  |
| 5 | 113.065 | 2.5 | 1.60311 / 60.7 | element 3 |
| 6 | 22.583 | 9.08 | 1.64769 / 33.8 | element 4 |
| 7 | 40.68 | 25.48 | air |  |
| 8 | infinity | 10 | air | stop |
| 9 | 55.656 | 6.24 | 1.51633 / 64.2 | element 5 |
| 10 | 244.093 | 16.09 | air |  |
| 11 | -137.776 | 2.2 | 1.834 / 37.2 | element 6 |
| 12 | 60.626 | 10.79 | 1.51633 / 64.2 | element 7 |
| 13 | -49.064 | 0.2 | air |  |
| 14 | 286.7 | 6.32 | 1.51633 / 64.2 | element 8 |
| 15 | -86.375 | 185.316211 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.5 | mm | 0.362 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
