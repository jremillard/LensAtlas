# Camera lens, 8 elements, 6 mm, f/1.89

- lens: US8369030B2/example-4
- source: US8369030B2
- example: Example 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 1.89
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Limited from the patent "Image forming lens, camera device, and
handheld terminal". It has 8 elements and 2 aspheric surfaces. The focal length is 6 mm at f/1.89,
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
| 1 | 29.553 | 1.2 | 1.497 / 81.54 | element 1 |
| 2 | 7.7 | 2.03 | air |  |
| 3 | 14.657 | 1.2 | 1.51633 / 64.06 | element 2 |
| 4 | 4.969 | 9.79 | air | asphere |
| 5 | 18.605 | 1.78 | 1.804 / 46.57 | element 3 |
| 6 | -45.719 | 6.16 | air |  |
| 7 | infinity | 3.5 | air | stop |
| 8 | 300 | 2.22 | 1.497 / 81.54 | element 4 |
| 9 | -7.249 | 1.17 | 1.69895 / 30.13 | element 5 |
| 10 | -26.903 | 0.2 | air |  |
| 11 | 14.941 | 1 | 1.65412 / 39.68 | element 6 |
| 12 | 9.545 | 2.92 | 1.497 / 81.54 | element 7 |
| 13 | -20.274 | 2.8 | air |  |
| 14 | 19.014 | 1.5 | 1.51633 / 64.06 | element 8, asphere |
| 15 | -2135.582 | 6.82 | air |  |
| 16 | infinity | 1.5 | 1.5 / 64 |  |
| 17 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.4 | -4.08087E-04 | -9.12948E-06 | -1.55692E-07 | -3.07007E-09 | -3.615E-11 | 2.1958E-14 | 8.93836E-15 |
| 14 | 0 | -2.75989E-04 | 1.94315E-06 | -1.43531E-07 | 1.93052E-09 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 4 | -1.95337E-15 |
| 14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
