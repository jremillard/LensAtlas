# Zoom lens, 10 elements, 4.45 to 12.7 mm, f/2.67 to 2.9

- lens: US6721106B2/example-2
- source: US6721106B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 12.7
- f_number: 2.67 to 2.9
- half_field_deg: 38.45 to 14.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 10 elements and 5
aspheric surfaces. The focal length is 4.45 to 12.7 mm at f/2.67 to 2.9, with a half field of 38.45
to 14.25 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d15 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 2.67 | 38.45 | 3.8 | 12.939 | 1.439 | 2.371 | 1.201781 |
| 2 | 7.8 | 2.9 | 23.3 | 6.823 | 5.191 | 7.835 | 0.7 | 1.20454 |
| 3 | 12.7 | 2.9 | 14.25 | 4.759 | 1.49 | 13.1 | 1.2 | 1.208287 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.628 | 1 | 1.58913 / 61.25 | element 1 |
| 2 | 5.734 | d2 | air |  |
| 3 | -17.691 | 0.8 | 1.522 / 52.2 | element 2, asphere |
| 4 | 8.55 | 1.669 | air | asphere |
| 5 | 14.585 | 1.5 | 1.84666 / 23.78 | element 3 |
| 6 | 75.547 | d6 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 10.478 | 1.73 | 1.78831 / 47.32 | element 4 |
| 9 | 48.647 | 0.1 | air |  |
| 10 | 5.925 | 2.491 | 1.58913 / 61.25 | element 5 |
| 11 | 20.627 | 0.01 | 1.514 / 42.83 | element 6 |
| 12 | 20.627 | 0.7 | 1.84666 / 23.78 | element 7 |
| 13 | 4.609 | 0.632 | air |  |
| 14 | 4.757 | 2.626 | 1.522 / 52.2 | element 8 |
| 15 | 14.654 | d15 | air | asphere |
| 16 | -50 | 1 | 1.5834 / 30.23 | element 9, asphere |
| 17 | 70.535 | 0.591 | air | asphere |
| 18 | -94.053 | 1.802 | 1.7859 / 43.93 | element 10 |
| 19 | -8.643 | d19 | air |  |
| 20 | infinity | 2 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 5.6623E-04 | -2.3264E-05 | 3.0123E-07 |
| 4 | 0 | 4.3838E-05 | -2.8329E-05 | 3.3275E-07 |
| 15 | 0 | 2.1324E-03 | 3.2366E-05 | 5.3566E-06 |
| 16 | 0 | 9.5453E-04 | -1.3928E-04 | 4.3729E-06 |
| 17 | 0 | 2.012E-03 | -1.3956E-04 | 3.8295E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 7.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 12.7 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
