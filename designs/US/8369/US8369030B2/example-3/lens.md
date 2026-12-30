# Camera lens, 8 elements, 6 mm, f/1.9

- lens: US8369030B2/example-3
- source: US8369030B2
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 1.9
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Limited from the patent "Image forming lens, camera device, and
handheld terminal". It has 8 elements and 2 aspheric surfaces. The focal length is 6 mm at f/1.9,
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
| 1 | 29.27 | 1.2 | 1.497 / 81.54 | element 1 |
| 2 | 8.686 | 1.93 | air |  |
| 3 | 16.3 | 1.3 | 1.51633 / 64.06 | element 2 |
| 4 | 4.996 | 10.82 | air | asphere |
| 5 | 18.093 | 1.74 | 1.816 / 46.62 | element 3 |
| 6 | -65.958 | 6.33 | air |  |
| 7 | infinity | 3.5 | air | stop |
| 8 | -117.284 | 2.16 | 1.497 / 81.54 | element 4 |
| 9 | -7.276 | 1.08 | 1.69895 / 30.13 | element 5 |
| 10 | -20.437 | 0.2 | air |  |
| 11 | 12.38 | 1 | 1.72825 / 28.46 | element 6 |
| 12 | 9.073 | 2.73 | 1.497 / 81.54 | element 7 |
| 13 | -34.716 | 3.41 | air |  |
| 14 | 17.213 | 1.5 | 1.51633 / 64.06 | element 8, asphere |
| 15 | 198.652 | 6.29 | air |  |
| 16 | infinity | 1.5 | 1.5 / 64 |  |
| 17 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.4 | -3.72757E-04 | -5.62333E-06 | -2.23363E-07 | -7.20448E-10 | -3.615E-11 | 2.1958E-14 | 8.93836E-15 |
| 14 | 0 | -3.07134E-04 | 2.41618E-06 | -1.97489E-07 | 2.81138E-09 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 4 | -1.95337E-15 |
| 14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
