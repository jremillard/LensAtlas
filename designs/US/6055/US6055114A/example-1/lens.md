# Zoom lens, 16 elements, 28.8 to 194 mm, f/2.9

- lens: US6055114A/example-1
- source: US6055114A
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.8 to 194
- f_number: 2.9
- half_field_deg: 37.83 to 6.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens optical system". It has 16 elements and
2 aspheric surfaces. The focal length is 28.8 to 194 mm at f/2.9, with a half field of 37.83 to 6.11
degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d21 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.9 | 37.825 | 1.5 | 4.6623 | 48.9055 | 28.7619 | 2.9672 | 38.000315 |
| 2 | 70 | 2.9 | 16.575 | 22.4101 | 5.4954 | 21.7913 | 10.034 | 4.3268 | 60.739904 |
| 3 | 140 | 2.9 | 8.475 | 40.679 | 5.4954 | 9.6248 | 2.457 | 5.0384 | 68.143502 |
| 4 | 194 | 2.9 | 6.11 | 47.9809 | 12.3558 | 1.75 | 1 | 4.3105 | 69.404424 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.8062 | 1.5 | 1.84666 / 23.83 | element 1 |
| 2 | 76.7425 | 1 | air |  |
| 3 | 76.9182 | 9.9 | 1.62041 / 60.35 | element 2 |
| 4 | -1133.1769 | 0.1 | air |  |
| 5 | 70.9581 | 6.7 | 1.6935 / 53.31 | element 3 |
| 6 | 253.4789 | d6 | air |  |
| 7 | 1674.5951 | 1.2 | 1.81474 / 37.03 | element 4, asphere |
| 8 | 30.435 | 7.75 | air |  |
| 9 | -200.8124 | 0.9 | 1.835 / 42.97 | element 5 |
| 10 | 41.4244 | 5.7 | 1.84666 / 23.83 | element 6 |
| 11 | -168.3388 | d11 | air |  |
| 12 | -52.68 | 1 | 1.67003 / 47.19 | element 7 |
| 13 | 42.4871 | 3.8 | 1.84666 / 23.83 | element 8 |
| 14 | 169.594 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 61.5342 | 4.9 | 1.49782 / 82.52 | element 9 |
| 17 | -197.1872 | 0.1 | air |  |
| 18 | 64.2715 | 5 | 1.49782 / 82.52 | element 10 |
| 19 | -193.6733 | 1.3 | air |  |
| 20 | -87.4033 | 0.8 | 1.834 / 37.35 | element 11 |
| 21 | -6013.1438 | d21 | air |  |
| 22 | 66.9795 | 4.3 | 1.6968 / 55.48 | element 12, asphere |
| 23 | -153.7929 | 9.2 | air |  |
| 24 | 78.6865 | 9.1 | 1.49782 / 82.52 | element 13 |
| 25 | -41.1071 | 0.1 | air |  |
| 26 | -160.5423 | 1 | 1.82027 / 29.69 | element 14 |
| 27 | 31.3268 | 6.45 | air |  |
| 28 | 110.2877 | 4.7 | 1.71736 / 29.5 | element 15 |
| 29 | -70.1805 | d29 | air |  |
| 30 | -38.0379 | 1 | 1.835 / 42.97 | element 16 |
| 31 | -59.036 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 4.5228 | 1.23744E-06 | -7.80256E-10 | 4.36329E-13 | -9.00276E-15 |
| 22 | 1.3824 | -5.0092E-06 | -2.89371E-09 | 1.16663E-12 | -9.00276E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.0002 | mm | 0.152 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.74 | mm | 0.243 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.1438 | mm | 0.273 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 194 | mm | 0.776 | printed | lens table of Example 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 69.4049 | mm | 0.278 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
