# Wide-angle lens, 5 elements, 18.05 mm, f/3.5

- lens: US5808808A/example-4
- source: US5808808A
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.05
- f_number: 3.5
- half_field_deg: 50.16
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 5
elements and 3 aspheric surfaces. The focal length is 18.05 mm at f/3.5, with a half field of 50.16
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.16 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.8617 | 5.059 | 1.8044 / 39.58 | element 1, asphere |
| 2 | 8.5912 | 5.568 | air |  |
| 3 | 21.3355 | 2.5 | 1.80518 / 25.43 | element 2 |
| 4 | 26.4212 | 7.558 | air |  |
| 5 | infinity | 0.36 | air | stop |
| 6 | 9.5251 | 2.392 | 1.80518 / 25.43 | element 3 |
| 7 | 6.1711 | 3.975 | 1.603 / 65.48 | element 4 |
| 8 | -20.0405 | 9.088 | air | asphere |
| 9 | -6.4386 | 2 | 1.497 / 81.61 | element 5 |
| 10 | -14.0232 | 7.062665 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.1551E-06 | -8.9212E-09 | -9.3665E-11 | 1.6433E-13 |
| 8 | 0 | 1.6904E-04 | 1.3085E-07 | 2.0119E-09 | 5.1169E-10 |
| 10 | 0 | 4.074E-05 | -4.7577E-08 | -1.1307E-09 | 3.0944E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.05 | mm | 0.0722 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
