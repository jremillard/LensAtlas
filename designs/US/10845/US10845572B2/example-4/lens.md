# Camera lens, 6 elements, 18.29 mm, f/2.87

- lens: US10845572B2/example-4
- source: US10845572B2
- example: Example 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.29
- f_number: 2.87
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging optical system, imaging device, and
portable information terminal device". It has 6 elements and 2 aspheric surfaces. The focal length
is 18.29 mm at f/2.87, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.932 | 0.8 | 1.51633 / 64.06 | element 1 |
| 2 | 14.947 | 1.79 | air | asphere |
| 3 | -20.736 | 0.6 | 1.6398 / 34.47 | element 2 |
| 4 | 7.987 | 2.82 | 1.883 / 40.76 | element 3 |
| 5 | -24.675 | 0.9 | air |  |
| 6 | infinity | 1.1 | air | stop |
| 7 | 14.854 | 2.72 | 1.883 / 40.76 | element 4 |
| 8 | -8.223 | 0.6 | 1.68893 / 31.07 | element 5 |
| 9 | 12.851 | 1.55 | air |  |
| 10 | -13.712 | 1.1 | 1.88202 / 37.22 | element 6 |
| 11 | -14.38 | 12.452 | air | asphere |
| 12 | infinity | 1.4 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.699812 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.67419E-04 | 1.46337E-05 | -1.15262E-06 | 8.30471E-08 | -2.7044E-09 | 3.79775E-11 |
| 11 | 1.42113 | 2.87593E-04 | 4.81917E-06 | 4.83416E-08 | 6.12592E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.29 | mm | 0.0732 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
