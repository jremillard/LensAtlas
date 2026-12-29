# Camera lens, 8 elements, 200 mm, f/5.6

- lens: US4840466A/example-2-with-auxiliary
- source: US4840466A
- example: Numerical Example 2 with auxiliary unit, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 5.6
- half_field_deg: 17.03
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Changeable magnification optical system".
It has 8 elements with spherical surfaces only. The focal length is 200 mm at f/5.6, with a half
field of 17.03 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.03 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.16 | 5 | 1.51633 / 64.1 | element 1 |
| 2 | 30.25 | 15.95 | air |  |
| 3 | 49.47 | 16.67 | 1.804 / 46.6 | element 2 |
| 4 | -73.6 | 5.36 | 1.60717 / 40.3 | element 3 |
| 5 | -641.62 | 2.67 | air |  |
| 6 | -102.27 | 4.29 | 1.74077 / 27.8 | element 4 |
| 7 | 58.87 | 3.54 | air |  |
| 8 | -209.65 | 16.67 | 1.804 / 46.6 | element 5 |
| 9 | -47.63 | 4.17 | air |  |
| 10 | infinity | 6.25 | air | stop |
| 11 | -221.73 | 7.92 | 1.68893 / 31.1 | element 6 |
| 12 | -45.2 | 4.37 | air |  |
| 13 | -38.74 | 3.33 | 1.883 / 40.8 | element 7 |
| 14 | 144.38 | 0.42 | air |  |
| 15 | 80.97 | 10.42 | 1.53256 / 45.9 | element 8 |
| 16 | -375.56 | 126.302916 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | lens table of Numerical Example 2 with auxiliary unit in text.md |
| bf | paraxial focus from the last surface of the table |  | 126.24 | mm | 0.505 | printed | lens table of Numerical Example 2 with auxiliary unit in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- This is the master unit of Numerical Example 2 with its auxiliary unit behind it.
