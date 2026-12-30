# Camera lens, 6 elements, 17.84 mm, f/2.87

- lens: US10845572B2/example-3
- source: US10845572B2
- example: Example 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.84
- f_number: 2.87
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging optical system, imaging device, and
portable information terminal device". It has 6 elements and 3 aspheric surfaces. The focal length
is 17.84 mm at f/2.87, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.961 | 0.8 | 1.51633 / 64.06 | element 1 |
| 2 | 13.937 | 1.92 | air | asphere |
| 3 | -25.434 | 0.6 | 1.64769 / 33.79 | element 2 |
| 4 | 7.318 | 2.79 | 1.883 / 40.76 | element 3 |
| 5 | -27.723 | 0.9 | air |  |
| 6 | infinity | 1.1 | air | stop |
| 7 | 15.266 | 2.62 | 1.883 / 40.76 | element 4 |
| 8 | -7.705 | 0.6 | 1.6727 / 32.1 | element 5 |
| 9 | 11.738 | 1.47 | air |  |
| 10 | -24.824 | 1.1 | 1.854 / 40.38 | element 6, asphere |
| 11 | -26.317 | 11.597 | air | asphere |
| 12 | infinity | 1.4 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.699807 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.72951E-04 | 3.24602E-06 | 5.33404E-08 | 2.01818E-08 | -9.51799E-10 | 1.9126E-11 |
| 10 | 0 | -3.28215E-04 | -1.8324E-05 | 0 | 0 | 0 | 0 |
| 11 | 19.98002 | 9.7327E-05 | -3.03423E-06 | -1.89893E-07 | 1.32511E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.84 | mm | 0.0714 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
