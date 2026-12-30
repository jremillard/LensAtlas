# Wide-angle lens, 8 elements, 10.19 mm, f/3.2

- lens: US11927723B2/example-4
- source: US11927723B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.19
- f_number: 3.2
- half_field_deg: 72.47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
in-vehicle system, and moving apparatus". It has 8 elements and 5 aspheric surfaces. The focal
length is 10.19 mm at f/3.2, with a half field of 72.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.053 | 3.5 | 1.5316 / 55.8 | element 1, asphere |
| 2 | 29.092 | 3.54 | air | asphere |
| 3 | 75.292 | 2.9 | 2.001 / 29.1 | element 2 |
| 4 | 6.864 | 8.58 | air |  |
| 5 | 27.784 | 0.5 | 1.83481 / 42.7 | element 3 |
| 6 | 8.223 | 0.1 | air |  |
| 7 | 9.912 | 2.17 | 1.5927 / 35.3 | element 4 |
| 8 | -9.576 | 2.96 | air |  |
| 9 | infinity | 1.73 | air | stop |
| 10 | 11.755 | 2.35 | 1.497 / 81.5 | element 5 |
| 11 | -8.572 | 3.94 | air |  |
| 12 | -4.812 | 1.4 | 1.95906 / 17.5 | element 6 |
| 13 | -19.811 | 0.1 | air |  |
| 14 | 20.63 | 4 | 1.5316 / 55.8 | element 7 |
| 15 | -117.854 | 0.1 | air | asphere |
| 16 | 6.463 | 2.48 | 1.5316 / 55.8 | element 8, asphere |
| 17 | 2532.55 | 2.37 | air | asphere |
| 18 | infinity | 1 | 1.51633 / 64.1 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.28068E-06 | 1.17264E-06 | 1.26655E-08 | -3.07829E-10 |
| 2 | 0 | 2.15124E-04 | 5.25881E-06 | -6.21104E-08 | 4.63043E-10 |
| 15 | 0 | -2.84723E-03 | 2.80342E-05 | 0 | 0 |
| 16 | 0 | -2.24242E-03 | -2.60492E-05 | 0 | 0 |
| 17 | 0 | -2.21403E-03 | 3.30765E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.19 | mm | 0.0408 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.03 | mm | 0.0161 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints 27 degrees as paraxial and 72.47 degrees as actual half angle. The image
  height is 5.20.
