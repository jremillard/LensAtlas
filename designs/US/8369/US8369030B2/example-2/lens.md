# Camera lens, 8 elements, 6 mm, f/1.8

- lens: US8369030B2/example-2
- source: US8369030B2
- example: Example 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 1.8
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Limited from the patent "Image forming lens, camera device, and
handheld terminal". It has 8 elements and 2 aspheric surfaces. The focal length is 6 mm at f/1.8,
with a half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.051 | 1.2 | 1.497 / 81.54 | element 1 |
| 2 | 9.754 | 1.33 | air |  |
| 3 | 16.3 | 1.2 | 1.51633 / 64.06 | element 2 |
| 4 | 4.933 | 9.5 | air | asphere |
| 5 | 18.712 | 1.77 | 1.816 / 46.62 | element 3 |
| 6 | -49.78 | 6.07 | air |  |
| 7 | infinity | 4.08 | air | stop |
| 8 | -42.553 | 2.22 | 1.497 / 81.54 | element 4 |
| 9 | -6.63 | 1 | 1.69895 / 30.13 | element 5 |
| 10 | -16.691 | 0.2 | air |  |
| 11 | 12.097 | 1 | 1.72825 / 28.46 | element 6 |
| 12 | 9.318 | 3.08 | 1.497 / 81.54 | element 7 |
| 13 | -26.148 | 3.87 | air |  |
| 14 | 16.494 | 1.5 | 1.51633 / 64.06 | element 8, asphere |
| 15 | 132.16 | 5.71 | air |  |
| 16 | infinity | 1.5 | 1.5 / 64 |  |
| 17 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.4 | -4.07064E-04 | -9.23532E-06 | -7.96701E-08 | -3.61167E-09 | -3.615E-11 | 2.1958E-14 | 8.93836E-15 |
| 14 | 0 | -3.5807E-04 | 5.60374E-07 | -1.61334E-07 | 1.41953E-09 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 4 | -1.95337E-15 |
| 14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
