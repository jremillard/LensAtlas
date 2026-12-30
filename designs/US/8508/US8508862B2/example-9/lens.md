# Camera lens, 4 elements, 4.44 mm, f/2

- lens: US8508862B2/example-9
- source: US8508862B2
- example: Example 9, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: 2
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 4 elements and 2 aspheric surfaces. The focal length is 4.44 mm at f/2, with a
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
| 1 | -200 | 0.9 | 1.58913 / 61.2 | element 1 |
| 2 | 3.0356 | 5.027 | air |  |
| 3 | infinity | 0.234 | air | stop |
| 4 | 5.8064 | 3 | 1.864 / 40.6 | element 2, asphere |
| 5 | -7.0066 | 0.578 | air | asphere |
| 6 | -12.6813 | 0.761 | 1.92286 / 18.9 | element 3 |
| 7 | 6.1165 | 0.217 | air |  |
| 8 | 9.388 | 2 | 1.62299 / 58.2 | element 4 |
| 9 | -6.4585 | 5.847 | air |  |
| 10 | infinity | 0.45 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.1576822628 | -1.520154484E-03 | 2.66251975E-03 | -9.758866928E-04 | -9.519067904E-04 | 1.245454952E-03 | -5.159403747E-04 | 9.677178223E-05 |
| 5 | -2.733952824 | 9.823966293E-05 | 3.370229172E-04 | 1.893714011E-03 | 2.972914701E-04 | -1.431260743E-03 | 9.742702943E-04 | -2.866958559E-04 |

| surface | A10 |
|---|---|
| 4 | -6.158874156E-06 |
| 5 | 3.596274216E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.44 | mm | 0.0178 | printed | lens table of Example 9 in text.md |
| f_1 | focal length of element 1 |  | -5.07 | mm | 0.006 | printed | table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the patent says that each lens has an F-number of about 2.0; the table has none.
- Field: a total angle of about 60 degrees is told for all lenses together, not next to the table.
