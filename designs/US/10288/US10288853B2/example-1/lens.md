# Zoom lens, 13 elements, 9 to 25.69 mm, f/2.06 to 2.87

- lens: US10288853B2/example-1
- source: US10288853B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 25.69
- f_number: 2.06 to 2.87
- half_field_deg: 41.4 to 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens and image pickup device". It has 13
elements and 7 aspheric surfaces. The focal length is 9 to 25.69 mm at f/2.06 to 2.87, with a half
field of 41.4 to 17.2 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d11 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.06 | 41.4 | 1.143 | 8.501 | 11.916 | 4.791 | 3.28 |
| 2 | 15.17 | 2.55 | 27.6 | 7.007 | 2.637 | 7.803 | 6.926 | 5.255 |
| 3 | 25.69 | 2.87 | 17.2 | 8.332 | 1.312 | 0.5 | 6.932 | 12.551 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.008 | 1 | 1.80518 / 25.5 | element 1 |
| 2 | 17.96 | 0.01 | 1.5141 / 42.6 | element 2 |
| 3 | 17.96 | 6.107 | 1.72342 / 38 | element 3 |
| 4 | 76.662 | d4 | air |  |
| 5 | 1327.539 | 1.312 | 1.80139 / 45.5 | element 4, asphere |
| 6 | 10.646 | 6.905 | air | asphere |
| 7 | -9.917 | 0.8 | 1.7725 / 49.6 | element 5 |
| 8 | -15.895 | 0.15 | air |  |
| 9 | 654.404 | 1.471 | 1.94595 / 18 | element 6 |
| 10 | -53.268 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 13.8 | 2.85 | 1.8208 / 42.7 | element 7, asphere |
| 13 | 80.769 | 0.754 | air | asphere |
| 14 | 23.045 | 0.9 | 1.82115 / 24.1 | element 8, asphere |
| 15 | 11.597 | 0.01 | 1.5141 / 42.6 | element 9 |
| 16 | 11.597 | 5.048 | 1.497 / 81.6 | element 10 |
| 17 | -14.416 | 0.15 | air |  |
| 18 | 17.089 | 0.6 | 1.69895 / 30.1 | element 11 |
| 19 | 9.273 | d19 | air |  |
| 20 | 45.834 | 2.945 | 1.497 / 81.6 | element 12 |
| 21 | -114.779 | d21 | air |  |
| 22 | -79.334 | 3.04 | 1.53048 / 55.7 | element 13, asphere |
| 23 | infinity | 2.94 | air | asphere |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.2446E-05 | 1.3671E-06 | -1.1269E-08 | 3.7237E-11 | 4.6734E-15 |
| 6 | -2.2368 | 1.4014E-04 | 8.7243E-07 | 2.3388E-08 | -1.3967E-11 | -8.4269E-13 |
| 12 | 0.19597 | 3.2377E-05 | 1.6868E-06 | 2.4332E-08 | -4.8235E-10 | 4.0295E-12 |
| 13 | 40.06 | 1.6688E-04 | 4.6919E-06 | 2.5739E-09 | 1.0557E-10 | -5.8813E-12 |
| 14 | -1.895 | -1.5401E-05 | 2.7551E-06 | -4.9448E-08 | 8.0347E-10 | -1.0522E-11 |
| 22 | 0 | 4.3715E-05 | -2.7242E-06 | -2.2939E-08 | 1.0303E-09 | -1.7298E-11 |
| 23 | 0 | 1.2676E-04 | -8.3953E-06 | 7.5832E-08 | -6.7301E-10 | 1.2033E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 15.17 | mm | 0.0607 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 25.69 | mm | 0.103 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks it (S).
