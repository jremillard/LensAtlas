# Camera lens, 8 elements, 6.02 mm, f/1.81

- lens: US8369030B2/example-1
- source: US8369030B2
- example: Example 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.02
- f_number: 1.81
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Limited from the patent "Image forming lens, camera device, and
handheld terminal". It has 8 elements and 2 aspheric surfaces. The focal length is 6.02 mm at
f/1.81, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.698 | 1.2 | 1.497 / 81.54 | element 1 |
| 2 | 8.1 | 2.22 | air |  |
| 3 | 17.5 | 1.2 | 1.51633 / 64.06 | element 2 |
| 4 | 5.063 | 9.6 | air | asphere |
| 5 | 18.344 | 1.71 | 1.83481 / 42.71 | element 3 |
| 6 | -85.084 | 6.68 | air |  |
| 7 | infinity | 3.5 | air | stop |
| 8 | infinity | 2.27 | 1.497 / 81.54 | element 4 |
| 9 | -7.572 | 1 | 1.72151 / 29.23 | element 5 |
| 10 | -20.507 | 0.2 | air |  |
| 11 | 12.858 | 1 | 1.65412 / 39.68 | element 6 |
| 12 | 8.287 | 3.03 | 1.497 / 81.54 | element 7 |
| 13 | -26.318 | 3.75 | air |  |
| 14 | 17.173 | 1.5 | 1.51633 / 64.06 | element 8, asphere |
| 15 | 107.573 | 6.38 | air |  |
| 16 | infinity | 1.5 | 1.5 / 64 |  |
| 17 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.45 | -3.25734E-04 | -9.32912E-06 | 7.29745E-08 | -6.48034E-09 |
| 14 | 0 | -2.92559E-04 | 2.21131E-06 | -1.61322E-07 | 2.26618E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.02 | mm | 0.0241 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
