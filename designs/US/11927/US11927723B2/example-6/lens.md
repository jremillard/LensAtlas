# Wide-angle lens, 8 elements, 10.22 mm, f/2.88

- lens: US11927723B2/example-6
- source: US11927723B2
- example: Example 6, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.22
- f_number: 2.88
- half_field_deg: 74.15
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
in-vehicle system, and moving apparatus". It has 8 elements and 5 aspheric surfaces. The focal
length is 10.22 mm at f/2.88, with a half field of 74.15 degrees.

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
- Half field: 74.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.188 | 3.2 | 1.76802 / 49.2 | element 1, asphere |
| 2 | 24.199 | 3.29 | air |  |
| 3 | -228.889 | 6.96 | 2.001 / 29.1 | element 2 |
| 4 | 10.02 | 8.81 | air |  |
| 5 | -18.328 | 2.5 | 1.92119 / 24 | element 3 |
| 6 | -11.757 | 9.91 | air |  |
| 7 | infinity | 2.86 | air | stop |
| 8 | 8.135 | 2.42 | 1.497 / 81.5 | element 4 |
| 9 | -24.121 | 1.42 | air |  |
| 10 | -38.446 | 4 | 1.497 / 81.5 | element 5 |
| 11 | -7.326 | 0.23 | air |  |
| 12 | -6.263 | 1 | 1.8081 / 22.8 | element 6 |
| 13 | -46.926 | 1.95 | air |  |
| 14 | 111.969 | 3.81 | 1.76802 / 49.2 | element 7, asphere |
| 15 | -7.016 | 0.76 | air | asphere |
| 16 | -13.261 | 2 | 1.76802 / 49.2 | element 8, asphere |
| 17 | 544.894 | 2.37 | air | asphere |
| 18 | infinity | 1 | 1.51633 / 64.1 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.18124E-05 | 3.93509E-08 | -4.48875E-09 | 4.72429E-12 |
| 14 | 507.374 | -1.43699E-03 | 1.18112E-05 | 0 | 0 |
| 15 | 0 | 3.1223E-04 | 1.59987E-05 | 0 | 0 |
| 16 | 0 | 1.04756E-03 | -1.42433E-05 | 0 | 0 |
| 17 | 0 | -1.49533E-03 | 1.20727E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.22 | mm | 0.0409 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.03 | mm | 0.0161 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints 27 degrees as paraxial and 74.15 degrees as actual half angle. The image
  height is 5.20.
