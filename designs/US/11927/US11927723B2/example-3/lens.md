# Wide-angle lens, 9 elements, 10.21 mm, f/3.5

- lens: US11927723B2/example-3
- source: US11927723B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.21
- f_number: 3.5
- half_field_deg: 69.58
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
in-vehicle system, and moving apparatus". It has 9 elements and 5 aspheric surfaces. The focal
length is 10.21 mm at f/3.5, with a half field of 69.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.941 | 3 | 1.55332 / 71.7 | element 1, asphere |
| 2 | 33.254 | 4.57 | air | asphere |
| 3 | 48.223 | 0.8 | 2.001 / 29.1 | element 2 |
| 4 | 5.316 | 9.16 | air |  |
| 5 | 32.237 | 0.5 | 1.90366 / 31.3 | element 3 |
| 6 | 8.497 | 1.74 | 1.6727 / 32.1 | element 4 |
| 7 | -9.508 | 2.91 | air |  |
| 8 | infinity | 2.74 | air | stop |
| 9 | 35.331 | 2.05 | 1.497 / 81.5 | element 5 |
| 10 | -9.796 | 2.42 | air |  |
| 11 | -15.369 | 4.6 | 1.497 / 81.5 | element 6 |
| 12 | -4.496 | 0.91 | 2.00272 / 19.3 | element 7 |
| 13 | -15.623 | 2.34 | air |  |
| 14 | 60.499 | 4 | 1.6935 / 53.2 | element 8 |
| 15 | 147.527 | 0.1 | air | asphere |
| 16 | 9.263 | 3.52 | 1.76802 / 49.2 | element 9, asphere |
| 17 | 485.398 | 2.37 | air | asphere |
| 18 | infinity | 1 | 1.51633 / 64.1 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.29512E-04 | -1.74347E-06 | -5.39848E-08 | 3.85932E-10 |
| 2 | 0 | 8.52223E-04 | -1.67993E-05 | 1.7058E-07 | -4.79887E-10 |
| 15 | 0 | -8.82748E-04 | 3.74824E-06 | 0 | 0 |
| 16 | 0 | -4.7511E-05 | -1.27201E-05 | 0 | 0 |
| 17 | 0 | -5.23871E-04 | 2.35842E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.21 | mm | 0.0408 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.03 | mm | 0.0161 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints 27 degrees as paraxial and 69.58 degrees as actual half angle. The image
  height is 5.20.
