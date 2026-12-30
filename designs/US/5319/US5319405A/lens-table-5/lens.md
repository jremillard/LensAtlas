# Camera lens, 6 elements, 51 mm, f/2.1

- lens: US5319405A/lens-table-5
- source: US5319405A
- example: Lens table 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51
- f_number: 2.1
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Camera system". It has 6 elements with
spherical surfaces only. The focal length is 51 mm at f/2.1, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.68 | 4.62 | 1.8061 / 40.9 | element 1 |
| 2 | 104.81 | 0.13 | air |  |
| 3 | 16.21 | 6.04 | 1.60311 / 60.7 | element 2 |
| 4 | 67.09 | 1.34 | 1.69895 / 30.1 | element 3 |
| 5 | 12.28 | 5.1 | air |  |
| 6 | infinity | 5.84 | air | stop |
| 7 | -16.68 | 1.27 | 1.64769 / 33.8 | element 4 |
| 8 | -38.33 | 2.86 | 1.7725 / 49.6 | element 5 |
| 9 | -26.43 | 0.13 | air |  |
| 10 | -1420.94 | 4.8 | 1.7725 / 49.6 | element 6 |
| 11 | -31.03 | 30.133228 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51 | mm | 0.204 | printed | lens table of Lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table prints a back focal distance of 32.14 mm for a far object. It is a misprint for 30.14
  mm: the table gives 30.13 mm, and the back focal distances 36.65 and 49.6 mm printed for the
  magnifications -0.129 and -0.383 are longer than 30.13 mm by f times the magnification.
