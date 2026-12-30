# Zoom lens, 12 elements, 7.404 to 71.82 mm, f/3.2 to 4.4

- lens: US6924938B2/example-3
- source: US6924938B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.404 to 71.82
- f_number: 3.2 to 4.4
- half_field_deg: 33.497 to 3.705
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 12 elements and 5 aspheric surfaces. The focal length is 7.404 to 71.82 mm at
f/3.2 to 4.4, with a half field of 33.497 to 3.705 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.404 | 3.2 | 33.497 | 0.532 | 22.11 | 12.6 | 3.02 | 2.407 | 4.874114 |
| 2 | 23.917 | not given | not given | 14.053 | 8.569 | 7.257 | 5.514 | 2.998 | 7.160949 |
| 3 | 71.82 | 4.4 | 3.705 | 21.478 | 1.164 | 1 | 17.5 | 1.7 | 2.882208 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.755 | 1.2 | 1.783 / 30.7 | element 1 |
| 2 | 27.999 | 4.458 | 1.619 / 60.3 | element 2 |
| 3 | 227.885 | 0.1 | air |  |
| 4 | 26.06 | 4.801 | 1.617 / 60.4 | element 3, asphere |
| 5 | -11645.225 | d5 | air |  |
| 6 | -279.679 | 1 | 1.832 / 37.3 | element 4, asphere |
| 7 | 10.975 | 3.231 | air |  |
| 8 | -61.442 | 0.8 | 1.541 / 65.3 | element 5 |
| 9 | 10.925 | 3.597 | 1.717 / 29.5 | element 6 |
| 10 | -15.956 | 0.8 | 1.773 / 49.6 | element 7 |
| 11 | 42.21 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 11.846 | 1.284 | 1.487 / 70.4 | element 8, asphere |
| 14 | 20.211 | d14 | air |  |
| 15 | 13.91 | 2.41 | 1.5 / 68.9 | element 9, asphere |
| 16 | -25.091 | 0.1 | air |  |
| 17 | 13.689 | 3.374 | 1.691 / 54.2 | element 10 |
| 18 | -18.625 | 3.5 | 1.787 / 33 | element 11 |
| 19 | 7.393 | d19 | air |  |
| 20 | 15.21 | 1.622 | 1.487 / 70.4 | element 12, asphere |
| 21 | -281.555 | d21 | air |  |
| 22 | infinity | 0.927 | 1.549 / 69.3 |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.5 | 1.5 / 64 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.149 | -1.2E-06 | -1.92E-09 | -1.76E-12 | -4.48E-15 |
| 6 | 326.153 | 2.64E-05 | -1.59E-07 | 1.4E-09 | -5.68E-12 |
| 13 | -2.285 | 1.04E-04 | -4.57E-07 | -1.7E-08 | 1.51E-12 |
| 15 | -0.902 | -4.24E-05 | 8.35E-08 | 3.56E-09 | -5.75E-11 |
| 20 | -0.226 | -6.12E-07 | -2.77E-07 | 5.93E-08 | -1.25E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.404 | mm | 0.0296 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 23.917 | mm | 0.0957 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 71.82 | mm | 0.287 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The last air space d21 cannot be right as printed: with it the image moves by some millimetres
  against the filter while zooming. The sum of d14 or d13, d19, d21 and the distance to the image is
  the same at all positions, so only the split between d21 and the last distance is wrong. The focal
  lengths do not depend on it.
