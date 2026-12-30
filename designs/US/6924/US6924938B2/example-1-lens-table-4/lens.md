# Zoom lens, 11 elements, 5.9 to 23.601 mm, f/2.79 to 3.41

- lens: US6924938B2/example-1-lens-table-4
- source: US6924938B2
- example: Example 1 lens table 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 23.601
- f_number: 2.79 to 3.41
- half_field_deg: 38.2 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 11 elements and 3 aspheric surfaces. The focal length is 5.9 to 23.601 mm at
f/2.79 to 3.41, with a half field of 38.2 to 11.1 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.9 | 2.79 | 38.2 | 1 | 15.853 | 1.835 | 0.998046 |
| 2 | 12.301 | not given | not given | 1.87 | 2.751 | 7.225 | 0.998062 |
| 3 | 23.601 | 3.41 | 11.1 | 19.269 | 1.002 | 6.494 | 0.997482 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.101 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 27.44 | 3.306 | 1.497 / 81.6 | element 2 |
| 3 | 100.995 | 0.1 | air |  |
| 4 | 26.505 | 2.824 | 1.72916 / 54.7 | element 3 |
| 5 | 70.464 | d5 | air | asphere |
| 6 | 28.455 | 0.8 | 1.883 / 40.8 | element 4 |
| 7 | 6.027 | 3.779 | air |  |
| 8 | -15.765 | 0.8 | 1.5168 / 64.2 | element 5 |
| 9 | 8.236 | 2.599 | 1.8061 / 33.3 | element 6 |
| 10 | 1529.601 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 10.421 | 1.809 | 1.6779 / 55.5 | element 7, asphere |
| 13 | -29.776 | 1.516 | air |  |
| 14 | 8.644 | 0.8 | 1.835 / 43 | element 8 |
| 15 | 4.195 | 2.733 | 1.6968 / 55.5 | element 9 |
| 16 | -7.222 | 2.126 | 1.8061 / 33.3 | element 10 |
| 17 | 6.041 | 3.461 | air |  |
| 18 | 8.57 | 2.475 | 1.497 / 81.6 | element 11, asphere |
| 19 | -22.851 | d19 | air |  |
| 20 | infinity | 1.98 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 2.46107 | -7.2424E-07 | -9.0307E-09 | 4.96805E-11 | -9.91944E-14 |
| 12 | 0.97492 | -2.21645E-04 | 4.93689E-07 | -3.04146E-07 | 1.17057E-08 |
| 18 | -1.91564 | 4.52271E-05 | 2.48651E-06 | 4.43265E-08 | -2.17094E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.051 | printed | lens table of Example 1 lens table 4 in text.md |
| f_2 | focal length | position 2 | 12.301 | mm | 0.0492 | printed | lens table of Example 1 lens table 4 in text.md |
| f_3 | focal length | position 3 | 23.601 | mm | 0.0944 | printed | lens table of Example 1 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A6 of surface 18 stands in the text as "2.4865IE-06". It is read as 2.48651E-06.
