# Camera lens, 6 elements, 18.45 mm, f/2.87

- lens: US10845572B2/example-6
- source: US10845572B2
- example: Example 6, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.45
- f_number: 2.87
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging optical system, imaging device, and
portable information terminal device". It has 6 elements and 3 aspheric surfaces. The focal length
is 18.45 mm at f/2.87, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.798 | 0.7 | 1.58313 / 59.38 | element 1 |
| 2 | 12.11 | 2.46 | air | asphere |
| 3 | -16.845 | 0.6 | 1.61293 / 37 | element 2 |
| 4 | 8.688 | 2.98 | 1.83481 / 42.72 | element 3 |
| 5 | -20.339 | 1.1 | air |  |
| 6 | infinity | 1.21 | air | stop |
| 7 | 11.799 | 2.94 | 1.83481 / 42.72 | element 4 |
| 8 | -8.814 | 0.5 | 1.6727 / 32.1 | element 5 |
| 9 | 11.699 | 1.6 | air |  |
| 10 | -17.164 | 1 | 1.9027 / 31 | element 6, asphere |
| 11 | -18.04 | 13.039 | air | asphere |
| 12 | infinity | 1.4 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.699907 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.25513E-04 | 5.62684E-06 | -3.11498E-07 | 2.96319E-08 | -9.92939E-10 | 1.49463E-11 |
| 10 | 0 | 2.67595E-04 | -7.23834E-08 | 0 | 0 | 0 | 0 |
| 11 | 8.02127 | 6.35106E-04 | 1.02195E-05 | -9.60305E-08 | 6.19345E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.45 | mm | 0.0738 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The coefficient A10 of surface 11 was lost and was added in the second check.
- The aspheric table was read again from the text of the patent in the second check: values of
  surface 11 were missing or had been read wrongly.
