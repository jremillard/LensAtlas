# Zoom lens, 7 elements, 3.66 to 14.2 mm, f/2.82 to 5.96

- lens: US8482861B2/example-1
- source: US8482861B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.66 to 14.2
- f_number: 2.82 to 5.96
- half_field_deg: 46.64 to 15.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 7 elements and 5 aspheric surfaces. The focal length is 3.66 to 14.2 mm at
f/2.82 to 5.96, with a half field of 46.64 to 15.28 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 3.66 | 2.82 | 46.64 | 14.08 | 1.32 | 1.27 | 3.29 |
| 2 | 9.27 | 4.39 | 22.72 | 3.28 | 2.57 | 7.4 | 2.53 |
| 3 | 14.2 | 5.96 | 15.28 | 1.28 | 2.38 | 14.39 | 2.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.748 | 1.05 | 1.864 / 40.6 | element 1 |
| 2 | 4.639 | 2.79 | air | asphere |
| 3 | 9.982 | 1.5 | 2.10225 / 16.8 | element 2, asphere |
| 4 | 15.905 | d4 | air |  |
| 5 | 5.263 | 1.56 | 1.7725 / 49.6 | element 3, asphere, stop |
| 6 | -125.715 | 0.61 | air |  |
| 7 | -9.506 | 0.8 | 1.84666 / 23.8 | element 4 |
| 8 | 33.292 | 1 | air |  |
| 9 | 37.457 | 1.03 | 1.59201 / 67 | element 5, asphere |
| 10 | -6.58 | d10 | air |  |
| 11 | -85.645 | 0.8 | 1.8061 / 33.3 | element 6 |
| 12 | 13.856 | d12 | air |  |
| 13 | 18.432 | 1.4 | 1.7725 / 49.6 | element 7, asphere |
| 14 | -52.076 | d14 | air |  |
| 15 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.62 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.16473 | 6.14057E-04 | 1.43063E-05 | -4.22062E-07 | 8.26115E-09 |
| 3 | -0.81106 | 1.11238E-04 | 5.60552E-06 | -1.86803E-07 | 3.88923E-09 |
| 5 | 0.147932 | 5.61479E-05 | 4.26195E-05 | -7.63667E-06 | 9.7079E-07 |
| 9 | -154.019 | -2.43592E-03 | -1.3408E-04 | 1.38647E-05 | -2.19415E-06 |
| 13 | 0 | -1.1287E-04 | 3.87531E-06 | -1.09143E-07 | 3.02799E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.66 | mm | 0.0146 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49 | mm | 0.018 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 9.27 | mm | 0.0371 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 14.2 | mm | 0.0568 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text only says that it belongs to the second lens unit. The printed entrance pupil
  position (6.01, 4.05, 3.37 mm behind the first surface) puts it at surface 5 at all three
  positions.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
