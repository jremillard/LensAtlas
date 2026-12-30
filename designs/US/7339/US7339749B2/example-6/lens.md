# Zoom lens, 6 elements, 6.447 to 18.553 mm, f/2.99 to 5.44

- lens: US7339749B2/example-6
- source: US7339749B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.447 to 18.553
- f_number: 2.99 to 5.44
- half_field_deg: 31.014 to 10.961
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation and Olympus Imaging Corp. from the patent "Zoom lens and imaging
system incorporating it". It has 6 elements and 5 aspheric surfaces. The focal length is 6.447 to
18.553 mm at f/2.99 to 5.44, with a half field of 31.01 to 10.96 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 6.447 | 2.99 | 31.014 | 13.53 | 5.5 | 1.67 |
| 2 | 10.973 | 3.96 | 18.295 | 6.29 | 10.43 | 1 |
| 3 | 18.553 | 5.44 | 10.961 | 1.5 | 17.27 | 1.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300.05 | 0.9 | 1.804 / 46.57 | element 1 |
| 2 | 6.45 | 1.8 | air |  |
| 3 | 15.428 | 2 | 1.82114 / 24.06 | element 2, asphere |
| 4 | 90.475 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 31.5 | 1.8 | 1.48749 / 70.44 | element 3, asphere |
| 7 | -8.912 | 0.2 | air | asphere |
| 8 | 5.451 | 2.51 | 1.6779 / 55.34 | element 4 |
| 9 | -8.486 | 0.8 | 1.5927 / 35.31 | element 5 |
| 10 | 3.36 | d10 | air |  |
| 11 | 221.891 | 2.3 | 1.52542 / 55.78 | element 6 |
| 12 | -10.272 | d12 | air | asphere |
| 13 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.8 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.76 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.14 | -1.53377E-04 | -4.69559E-06 | -3.81572E-07 | 1.21558E-08 |
| 4 | 0 | -3.83875E-04 | -1.32313E-05 | 1.05382E-07 | -1.33184E-09 |
| 6 | -222.219 | -4.4647E-04 | -1.56452E-04 | 4.01062E-06 | 0 |
| 7 | 2.239 | -2.75746E-04 | -6.35509E-05 | 2.00725E-06 | 0 |
| 12 | -1.266 | 1.46615E-04 | -1.81005E-06 | -4.95228E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.447 | mm | 0.0258 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 10.973 | mm | 0.0439 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 18.553 | mm | 0.0742 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
