# Camera lens, 10 elements, 34.3 mm, f/1.45

- lens: US10067322B2/example-2
- source: US10067322B2
- example: Example 2, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.3
- f_number: 1.45
- half_field_deg: 32.24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system, and optical apparatus
including the same". It has 10 elements and 2 aspheric surfaces. The focal length is 34.3 mm at
f/1.45, with a half field of 32.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 566.494 | 2.59 | 1.84666 / 23.8 | element 1 |
| 2 | 39.737 | 6.58 | air |  |
| 3 | 121.013 | 3.52 | 1.58313 / 59.4 | element 2 |
| 4 | 48.234 | 12.5 | air | asphere |
| 5 | 81.457 | 7.64 | 2.001 / 29.1 | element 3 |
| 6 | -130.112 | 7.12 | air |  |
| 7 | 59.439 | 3.79 | 1.883 / 40.8 | element 4 |
| 8 | 363.856 | 11.14 | air |  |
| 9 | 227.235 | 5.79 | 1.804 / 46.6 | element 5 |
| 10 | -34.813 | 1.49 | 1.738 / 32.3 | element 6 |
| 11 | 45.739 | 5.63 | air |  |
| 12 | infinity | 6.15 | air | stop |
| 13 | -21.393 | 1.5 | 1.78472 / 25.7 | element 7 |
| 14 | 149.913 | 4.91 | 1.72916 / 54.7 | element 8 |
| 15 | -52.78 | 1.04 | air |  |
| 16 | 82.184 | 7.53 | 1.59522 / 67.7 | element 9 |
| 17 | -36.228 | 0.21 | air |  |
| 18 | -331.187 | 4.09 | 1.854 / 40.4 | element 10, asphere |
| 19 | -55.434 | 39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.24791E-06 | -1.47222E-09 | 1.06536E-12 | -1.31255E-15 |
| 18 | 0 | -5.97888E-06 | -3.8365E-11 | -9.52349E-12 | 1.07757E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.3 | mm | 0.137 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.156 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
