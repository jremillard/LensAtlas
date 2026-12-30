# Zoom lens, 8 elements, 4.65117 to 13.29161 mm, f/2.5 to 4.8337

- lens: US7365910B2/example-4
- source: US7365910B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.65117 to 13.29161
- f_number: 2.5 to 4.8337
- half_field_deg: 34.2 to 12.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic image pickup system". It has 8
elements and 3 aspheric surfaces. The focal length is 4.65117 to 13.29161 mm at f/2.5 to 4.8337,
with a half field of 34.2 to 12.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 4.65117 | 2.5 | 34.2 | 13.35295 | 1.22323 | 0.94992 |
| 2 | 7.85007 | 3.4944 | 20.85 | 7.17214 | 4.89168 | 3.89804 |
| 3 | 13.29161 | 4.8337 | 12.35 | 2 | 2.01917 | 12.56077 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.0184 | 0.7437 | 1.804 / 46.57 | element 1 |
| 2 | 7.3275 | 1.3049 | air |  |
| 3 | infinity | 4 | 1.804 / 46.57 |  |
| 4 | infinity | 3.5133 | 1.804 / 46.57 |  |
| 5 | infinity | 0.3 | air |  |
| 6 | -31.2038 | 0.7673 | 1.804 / 46.57 | element 2 |
| 7 | 15.2085 | 1.576 | air |  |
| 8 | 33.1818 | 1.5628 | 1.84666 / 23.78 | element 3, asphere |
| 9 | -29.4113 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 20.3172 | 1.9876 | 1.58913 / 61.26 | element 4, asphere |
| 12 | -14.3558 | 0.1387 | air |  |
| 13 | 7.0863 | 2.5021 | 1.48749 / 70.23 | element 5 |
| 14 | -521.1337 | 0.0001 | air |  |
| 15 | 217.6721 | 5.9501 | 1.84666 / 23.78 | element 6 |
| 16 | 4.534 | d16 | air |  |
| 17 | 10.1062 | 1.8686 | 1.603 / 65.44 | element 7 |
| 18 | 46.594 | d18 | air |  |
| 19 | -22.5387 | 2.3721 | 1.58913 / 61.26 | element 8, asphere |
| 20 | -5.8538 | 0.4297 | air |  |
| 21 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.8 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.3824 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 1.9221 | 1.0674E-04 | 7.5509E-07 | -6.9692E-08 |
| 11 | 0 | -1.4582E-04 | 4.2034E-08 | 1.1204E-08 |
| 19 | 0 | -1.8514E-03 | 6.5803E-06 | -9.0686E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.65117 | mm | 0.0186 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- At positions 2 and 3 the table gives 7.91 and 13.46 mm, about 1 % more than printed, and the image
  moves by 0.7 mm. One number of the table has a misprint that could not be found.
