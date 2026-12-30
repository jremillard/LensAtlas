# Camera lens, 8 elements, 6 mm, f/1.81

- lens: US8369030B2/example-5
- source: US8369030B2
- example: Example 5, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 1.81
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Limited from the patent "Image forming lens, camera device, and
handheld terminal". It has 8 elements and 2 aspheric surfaces. The focal length is 6 mm at f/1.81,
with a half field of 39 degrees.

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
| 1 | 19.183 | 1.2 | 1.497 / 81.54 | element 1 |
| 2 | 7.211 | 2.73 | air |  |
| 3 | 17.166 | 1.2 | 1.51633 / 64.06 | element 2 |
| 4 | 5.1 | 8.88 | air | asphere |
| 5 | 19.824 | 1.78 | 1.804 / 46.57 | element 3 |
| 6 | -40.598 | 6.37 | air |  |
| 7 | infinity | 3.62 | air | stop |
| 8 | -42.485 | 2.1 | 1.497 / 81.54 | element 4 |
| 9 | -6.923 | 1 | 1.69895 / 30.13 | element 5 |
| 10 | -20.101 | 0.2 | air |  |
| 11 | 15.665 | 1 | 1.65412 / 39.68 | element 6 |
| 12 | 9.801 | 3.2 | 1.497 / 81.54 | element 7 |
| 13 | -16.209 | 0.5 | air |  |
| 14 | 34.338 | 1.5 | 1.497 / 81.54 | element 8, asphere |
| 15 | -39.847 | 9.02 | air |  |
| 16 | infinity | 1.5 | 1.5 / 64 |  |
| 17 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.4 | -4.12565E-04 | -5.03316E-06 | -3.48931E-07 | 1.11294E-09 | -3.615E-11 | 2.1958E-14 | 8.93836E-15 |
| 14 | 0 | -2.37812E-04 | 2.58524E-06 | -1.51407E-07 | 2.43679E-09 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 4 | -1.95337E-15 |
| 14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
