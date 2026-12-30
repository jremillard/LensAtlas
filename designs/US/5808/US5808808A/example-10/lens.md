# Camera lens, 5 elements, 20.05 mm, f/3.6

- lens: US5808808A/example-10
- source: US5808808A
- example: Example 10, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.05
- f_number: 3.6
- half_field_deg: 44.92
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 5
elements and 3 aspheric surfaces. The focal length is 20.05 mm at f/3.6, with a half field of 44.92
degrees.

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
- Half field: 44.92 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.1433 | 1.9 | 1.497 / 81.61 | element 1 |
| 2 | 15.1994 | 32.539 | air | asphere |
| 3 | 11.5686 | 4.919 | 1.7859 / 44.19 | element 2 |
| 4 | 5.6481 | 5.171 | 1.603 / 65.48 | element 3 |
| 5 | -21.88 | 0.609 | 1.7552 / 27.51 | element 4 |
| 6 | -48.7502 | 1 | air | asphere |
| 7 | infinity | 15.361 | air | stop |
| 8 | -13.4149 | 1.5 | 1.497 / 81.61 | element 5, asphere |
| 9 | -34.1205 | 7.028497 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.284E-06 | 1.2264E-07 | -9.0113E-10 | 2.8559E-12 |
| 6 | 0 | 2.7182E-05 | -2.0372E-06 | 0 | 0 |
| 8 | 0 | -4.4588E-05 | -4.2431E-06 | 7.312E-08 | -5.1848E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.05 | mm | 0.0802 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
