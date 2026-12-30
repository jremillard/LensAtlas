# Zoom lens, 11 elements, 5.63 to 56.31 mm, f/3.38 to 5.8

- lens: US7336426B2/example-2
- source: US7336426B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.63 to 56.31
- f_number: 3.38 to 5.8
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Image pickup optical system and image
pickup apparatus". It has 11 elements and 6 aspheric surfaces. The focal length is 5.63 to 56.31 mm
at f/3.38 to 5.8, with a half field of 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.63 | 3.38 | 3 | 0.7 | 20.269 | 1.455 | 7.701 | 1.51 | 1.181839 |
| 2 | 17.81 | 4.3 | not given | 11.058 | 5.804 | 8.054 | 3.587 | 5.625 | 1.182054 |
| 3 | 56.31 | 5.8 | not given | 22.026 | 0.743 | 15.87 | 5.454 | 3.758 | 1.16182 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.861 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 17.284 | 0.31 | air |  |
| 3 | 17.791 | 3.27 | 1.72916 / 54.67 | element 2 |
| 4 | 364.055 | d4 | air |  |
| 5 | 33.052 | 0.7 | 1.883 / 40.8 | element 3 |
| 6 | 5.948 | 3.42 | air |  |
| 7 | -17.231 | 0.7 | 1.72916 / 54.67 | element 4 |
| 8 | 24.166 | 0.1 | air |  |
| 9 | 13.556 | 1.57 | 1.92286 / 20.88 | element 5 |
| 10 | 90.24 | d10 | air |  |
| 11 | infinity | 0.8 | air | stop |
| 12 | 163.463 | 1.21 | 1.7725 / 49.62 | element 6 |
| 13 | -27.139 | 0.1 | air |  |
| 14 | 5.753 | 2.31 | 1.497 / 81.61 | element 7 |
| 15 | -18.502 | 1.07 | air |  |
| 16 | -12.169 | 0.7 | 1.8061 / 33.27 | element 8 |
| 17 | 18.601 | 0.79 | air |  |
| 18 | 15.475 | 1.18 | 1.53048 / 55.72 | element 9, asphere |
| 19 | 415.54 | d19 | air | asphere |
| 20 | 14.452 | 0.7 | 1.6028 / 28.3 | element 10, asphere |
| 21 | 7.049 | d21 | air | asphere |
| 22 | 8.03 | 2.04 | 1.53048 / 55.72 | element 11, asphere |
| 23 | 43.972 | d23 | air | asphere |
| 24 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 9.0966309E-04 | 6.0666976E-05 | 1.2490337E-06 | -1.5045257E-07 |
| 19 | 0 | 2.0248919E-03 | 8.8912861E-05 | 4.1265896E-06 | -1.3462864E-07 |
| 20 | 0 | -2.2018853E-03 | 7.5736074E-05 | 5.2627791E-06 | -1.8486094E-07 |
| 21 | 0 | -2.7606143E-03 | 1.1129109E-04 | 1.9398945E-06 | -2.3516025E-08 |
| 22 | 0 | -4.2207435E-04 | -6.748385E-08 | -1.0061393E-06 | -5.0608301E-08 |
| 23 | 0 | -3.7432804E-04 | 3.4635313E-05 | -4.725415E-06 | 6.3429667E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.63 | mm | 0.0225 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 17.81 | mm | 0.0712 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 56.31 | mm | 0.225 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
