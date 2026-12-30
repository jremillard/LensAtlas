# Camera lens, 4 elements, 4.45 mm, f/2

- lens: US8508862B2/example-4
- source: US8508862B2
- example: Example 4, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.45
- f_number: 2
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 4 elements and 2 aspheric surfaces. The focal length is 4.45 mm at f/2, with a
half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.0219 | 0.9 | 1.58913 / 61.2 | element 1 |
| 2 | 2.8336 | 2.266 | air |  |
| 3 | infinity | 0.216 | air | stop |
| 4 | 6.4202 | 3 | 1.883 / 40.8 | element 2 |
| 5 | -6.3159 | 0.934 | air |  |
| 6 | -4.7096 | 0.732 | 1.92286 / 18.9 | element 3 |
| 7 | 82.2091 | 0.2 | air |  |
| 8 | 5.1718 | 2 | 1.69098 / 53 | element 4, asphere |
| 9 | -8.3348 | 5.663 | air | asphere |
| 10 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | -0.046963839 | -4.830080884E-04 | 3.054113665E-03 | 3.710340621E-04 | -1.072789356E-03 | 1.570986744E-03 | -8.252176837E-04 | 2.023334916E-04 |
| 9 | -9.993034151 | -4.717932764E-04 | 4.90758825E-03 | 1.115071662E-03 | -3.344862971E-04 | -9.715759839E-04 | 2.117567352E-03 | -1.181394083E-03 |

| surface | A10 |
|---|---|
| 8 | -1.494283234E-05 |
| 9 | 2.356282869E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | lens table of Example 4 in text.md |
| f_1 | focal length of element 1 |  | -3.97 | mm | 0.006 | printed | table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the patent says that each lens has an F-number of about 2.0; the table has none.
- Field: a total angle of about 60 degrees is told for all lenses together, not next to the table.
