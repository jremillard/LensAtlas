# Camera lens, 7 elements, 90 mm, f/4

- lens: US5303087A/example-1
- source: US5303087A
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90
- f_number: 4
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type lens". It has 7 elements
and 4 aspheric surfaces. The focal length is 90 mm at f/4, with a half field of 31.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.4 | 9 | 1.78472 / 25.7 | element 1 |
| 2 | 1117.99 | 0.5 | air |  |
| 3 | 222.16 | 5 | 1.71299 / 53.8 | element 2 |
| 4 | 45.38 | 70 | air |  |
| 5 | 106.67 | 3 | 1.49171 / 57.4 | element 3, asphere |
| 6 | 106.67 | 55 | air | asphere |
| 7 | -98.34 | 5 | 1.78472 / 25.7 | element 4 |
| 8 | 431.72 | 10 | 1.7725 / 49.6 | element 5 |
| 9 | -133 | 0.5 | air |  |
| 10 | 299.99 | 17 | 1.71299 / 53.8 | element 6 |
| 11 | -90.72 | 0.5 | air |  |
| 12 | 734.12 | 5 | 1.47171 / 57.4 | element 7, asphere |
| 13 | 734.12 | 183.287044 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 9.314E-06 | 3.03E-09 | 1.904E-12 |
| 6 | 0 | 1.01E-05 | 3.806E-09 | 2.835E-12 |
| 12 | 0 | 1.946E-06 | -4.265E-11 | -1.258E-13 |
| 13 | 0 | 2.324E-06 | 9.915E-11 | -1.519E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90 | mm | 0.36 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image: the patent prints SK = 186 mm, the distance from the last surface to the near image point.
  It is longer than the last thickness here, which is for an object at infinity. The patent prints
  no magnification.
