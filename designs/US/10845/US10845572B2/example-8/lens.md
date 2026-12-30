# Camera lens, 6 elements, 17 mm, f/2.96

- lens: US10845572B2/example-8
- source: US10845572B2
- example: Example 8, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17
- f_number: 2.96
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging optical system, imaging device, and
portable information terminal device". It has 6 elements and 3 aspheric surfaces. The focal length
is 17 mm at f/2.96, with a half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.439 | 0.7 | 1.55332 / 71.68 | element 1 |
| 2 | 11.871 | 2.65 | air | asphere |
| 3 | -18.019 | 0.61 | 1.64769 / 33.79 | element 2 |
| 4 | 8.316 | 2.48 | 1.883 / 40.76 | element 3 |
| 5 | -21.55 | 0.9 | air |  |
| 6 | infinity | 1.11 | air | stop |
| 7 | 12.474 | 2.65 | 1.883 / 40.76 | element 4 |
| 8 | -8.112 | 0.5 | 1.68893 / 31.07 | element 5 |
| 9 | 11.685 | 1.48 | air |  |
| 10 | -17.538 | 1 | 1.80625 / 40.91 | element 6, asphere |
| 11 | -19.9 | 11.493 | air | asphere |
| 12 | infinity | 1.4 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.699293 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.73421E-04 | 9.5762E-06 | -5.17927E-07 | 4.42696E-08 | -1.46086E-09 | 2.35256E-11 |
| 10 | 0 | 1.38887E-04 | -5.0777E-06 | 0 | 0 | 0 | 0 |
| 11 | 11.77417 | 6.26999E-04 | 1.153E-05 | -2.66704E-07 | 1.30462E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17 | mm | 0.068 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
