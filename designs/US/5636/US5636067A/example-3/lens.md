# Camera lens, 5 elements, 38.04 mm, f/2.87

- lens: US5636067A/example-3
- source: US5636067A
- example: Example 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38.04
- f_number: 2.87
- half_field_deg: 29.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Taking lens system". It has 5 elements
and 2 aspheric surfaces. The focal length is 38.04 mm at f/2.87, with a half field of 29.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.1755 | 5.832 | 1.816 / 46.62 | element 1, asphere |
| 2 | 69.1339 | 0.4 | air |  |
| 3 | 36.0631 | 1.165 | 1.69895 / 30.12 | element 2 |
| 4 | 9.5797 | 4.5 | air |  |
| 5 | infinity | 2.28 | air | stop |
| 6 | 38.4915 | 4.539 | 1.7725 / 49.66 | element 3 |
| 7 | -10.2794 | 0.978 | 1.53256 / 45.91 | element 4 |
| 8 | 24.9835 | 1.034 | air |  |
| 9 | 102.4825 | 1.587 | 1.56907 / 71.3 | element 5, asphere |
| 10 | -160.6628 | 23.933007 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.6268E-05 | -1.5704E-07 | 3.7071E-10 | -4.9536E-12 |
| 9 | 0 | -1.7724E-05 | 9.0155E-08 | -1.5695E-09 | -1.828E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.04 | mm | 0.152 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 23.93 | mm | 0.0957 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
