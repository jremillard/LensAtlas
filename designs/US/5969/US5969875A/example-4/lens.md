# Projection lens, 11 elements, 25.09 mm, f/2

- lens: US5969875A/example-4
- source: US5969875A
- example: Example 4, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.09
- f_number: 2
- half_field_deg: 27.85
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Projecting optical system". It has 11
elements with spherical surfaces only. The focal length is 25.09 mm at f/2, with a half field of
27.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.79 | 15.99 | 1.51633 / 64.2 | element 1 |
| 2 | -3217.3 | 0.2 | air |  |
| 3 | 43.77 | 3.2 | 1.60311 / 60.7 | element 2 |
| 4 | 26.2 | 15.73 | air |  |
| 5 | -83.17 | 2.5 | 1.60311 / 60.7 | element 3 |
| 6 | 30.55 | 8.46 | air |  |
| 7 | 769.54 | 4.96 | 1.51633 / 64.2 | element 4 |
| 8 | -76.21 | 8.46 | air |  |
| 9 | -63.48 | 2 | 1.60311 / 60.7 | element 5 |
| 10 | 30.55 | 8.25 | air |  |
| 11 | 192.19 | 7.38 | 1.84666 / 23.8 | element 6 |
| 12 | -56.72 | 20.05 | air |  |
| 13 | -38.4 | 9.21 | 1.51633 / 64.2 | element 7 |
| 14 | -30.39 | 0.18 | air |  |
| 15 | -169.63 | 2.5 | 1.84666 / 23.8 | element 8 |
| 16 | 49.37 | 12.03 | 1.60311 / 60.7 | element 9 |
| 17 | -68.72 | 0.2 | air |  |
| 18 | 98.74 | 7.54 | 1.60311 / 60.7 | element 10 |
| 19 | -98.74 | 15 | air |  |
| 20 | infinity | 58.93 | air | stop |
| 21 | 32.28 | 8 | 1.51633 / 64.2 | element 11 |
| 22 | infinity | 10.034644 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.09 | mm | 0.1 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
