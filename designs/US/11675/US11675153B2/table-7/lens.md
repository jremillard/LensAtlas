# Wide-angle lens, 7 elements, 4.22 mm, f/2.8

- lens: US11675153B2/table-7
- source: US11675153B2
- example: Table 7, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 2.8
- half_field_deg: 67
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by RAYS OPTICS INC. from the patent "Lens assembly". It has 7 elements and 2
aspheric surfaces. The focal length is 4.22 mm at f/2.8, with a half field of 67 degrees.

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
- Half field: 67.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.85 | 2.63 | 1.76 / 52.33 | element 1 |
| 2 | 4.28 | 2.79 | air |  |
| 3 | -59.56 | 0.8 | 1.55 / 75.5 | element 2 |
| 4 | 4.44 | 1 | air |  |
| 5 | 12.19 | 3.92 | 2 / 25.458 | element 3 |
| 6 | 164.62 | 0.81 | air |  |
| 7 | infinity | 0.44 | air | stop |
| 8 | 10.36 | 3.6 | 1.6 / 65.46 | element 4 |
| 9 | -3.39 | 0.79 | 1.72 / 29.51 | element 5 |
| 10 | -7.57 | 0.1 | air |  |
| 11 | 13.58 | 2.85 | 1.5 / 81.61 | element 6 |
| 12 | -8.63 | 1.7 | air |  |
| 13 | -20.17 | 1.2 | 1.68 / 31.3 | element 7, asphere |
| 14 | -400 | 1.95 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.17 |  |
| 16 | infinity | 3.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 12.438 | -4.45E-03 | 4E-05 | -6.21E-06 | 6.72E-07 | -2.04E-08 |
| 14 | 27.743 | -3.5E-03 | 8.4E-05 | -2.19E-06 | 1.67E-07 | -4.4E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.03 | printed | lens table of Table 7 in text.md |
| ih | image height of the chief ray, magnitude | 67.0 deg | 5.15 | mm | 0.103 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 4.246 mm and the patent prints 4.22. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
