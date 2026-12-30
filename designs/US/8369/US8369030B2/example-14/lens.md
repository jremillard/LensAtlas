# Camera lens, 8 elements, 5.95 mm, f/1.95

- lens: US8369030B2/example-14
- source: US8369030B2
- example: Example 14, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.95
- f_number: 1.95
- half_field_deg: 19.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Limited from the patent "Image forming lens, camera device, and
handheld terminal". It has 8 elements and 2 aspheric surfaces. The focal length is 5.95 mm at
f/1.95, with a half field of 19.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.445 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.546 | 1.51 | 1.43875 / 94.94 | element 1 |
| 2 | 7.305 | 2.83 | air |  |
| 3 | 16.133 | 1.13 | 1.51633 / 64.06 | element 2 |
| 4 | 5.011 | 9.91 | air | asphere |
| 5 | 15.571 | 1.87 | 1.816 / 46.62 | element 3 |
| 6 | infinity | 7.45 | air |  |
| 7 | infinity | 3.7 | air | stop |
| 8 | infinity | 1.89 | 1.497 / 81.54 | element 4 |
| 9 | -7.542 | 1.33 | 1.72047 / 34.71 | element 5 |
| 10 | -26.005 | 0.1 | air |  |
| 11 | 9.634 | 1.05 | 1.834 / 37.16 | element 6 |
| 12 | 6.84 | 2.09 | 1.497 / 81.54 | element 7 |
| 13 | 139.168 | 2.02 | air |  |
| 14 | 39.054 | 1.79 | 1.497 / 81.5 | element 8, asphere |
| 15 | -14.913 | 2.13 | air |  |
| 16 | infinity | 1.5 | 1.54892 / 69.31 |  |
| 17 | infinity | 7.696695 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.4 | -4.4138E-04 | -8.9004E-06 | -1.8901E-07 | -2.0482E-09 | -3.615E-11 | -2.1958E-14 | 8.93836E-15 |
| 14 | 0 | -3.4075E-04 | 1.05E-06 | 9.7822E-09 | -1.1862E-09 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 4 | -1.9534E-15 |
| 14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.95 | mm | 0.0238 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
