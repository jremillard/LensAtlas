# Camera lens, 2 elements, 36.23 mm, f/8

- lens: US5978159A/example-5
- source: US5978159A
- example: Example 5, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.23
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Hybrid photographic objective". It has 2
elements and 3 aspheric surfaces. The focal length is 36.23 mm at f/8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.4034 | air | stop |
| 2 | 6.58384 | 1.2 | 1.57099 / 50.8 | element 1, asphere |
| 3 | 6.87553 | 0 | air |  |
| 4 | 6.87561 | 2.30073 | air | asphere |
| 5 | -13.9888 | 1.2 | 1.63854 / 55.38 | element 2 |
| 6 | -9.9466 | 33.882364 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.6318 | -1.1042E-04 | 4.02E-05 | -2.8152E-06 | 1.2034E-07 |
| 4 | -0.0765 | 2.9184E-05 | 6.4199E-07 | 6.4026E-09 | 5.2385E-10 |
| 6 | -0.2013 | 5.1608E-05 | -1.1148E-06 | 6.8045E-08 | -8.1066E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.23 | mm | 0.145 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 33.79 | mm | 0.135 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 5 is printed as -13.4888 and taken as -13.9888. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
