# Zoom lens, 19 elements, 14.4 to 27.4 mm, f/2.9 to 2.91

- lens: US11448893B2/example-3
- source: US11448893B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 27.4
- f_number: 2.9 to 2.91
- half_field_deg: 57.5 to 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 19 elements and 3 aspheric surfaces. The focal
length is 14.4 to 27.4 mm at f/2.9 to 2.91, with a half field of 57.5 to 37.5 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d18 | d19 | d24 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.4 | 2.9 | 57.5 | 35.243 | 2 | 2.445 | 17.965 | 38.131371 |
| 2 | 17 | 2.91 | 51.9 | 24.867 | 5.397 | 4.222 | 13.782 | 40.53652 |
| 3 | 27.4 | 2.91 | 37.5 | 1.7 | 15.138 | 2.415 | 1.9 | 54.226804 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57 | 3 | 1.804 / 46.6 | element 1 |
| 2 | 33.5 | 8 | air |  |
| 3 | 44.32444 | 2.8 | 1.74389 / 49.5 | element 2 |
| 4 | 20.56616 | 14 | air | asphere |
| 5 | 116.70614 | 1.9 | 1.741 / 52.7 | element 3 |
| 6 | 42.67501 | 0.2 | 1.56093 / 36.6 | element 4 |
| 7 | 44.45109 | 10.915 | air | asphere |
| 8 | -78.51969 | 2 | 1.59319 / 67.9 | element 5 |
| 9 | 192.14467 | 1.855 | air |  |
| 10 | 66.4624 | 5.433 | 1.90265 / 35.7 | element 6 |
| 11 | -1079.1854 | d11 | air |  |
| 12 | 98.22853 | 1.15 | 1.816 / 46.6 | element 7 |
| 13 | 30.82561 | 4.765 | 1.48749 / 70.4 | element 8 |
| 14 | -209.88034 | 0.2 | air |  |
| 15 | 65.38068 | 2.237 | 1.7725 / 49.6 | element 9 |
| 16 | 219.70389 | 9.164 | air |  |
| 17 | 432.6692 | 2.537 | 1.59349 / 67 | element 10 |
| 18 | -77.14457 | d18 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | -92.08988 | 1.15 | 1.59349 / 67 | element 11 |
| 21 | -1802.188 | 2.5 | air |  |
| 22 | -92.45942 | 1.15 | 1.6968 / 55.5 | element 12 |
| 23 | 89.65294 | 2.196 | 1.902 / 25.3 | element 13 |
| 24 | 1874.5551 | d24 | air |  |
| 25 | 30 | 4 | 1.741 / 52.7 | element 14 |
| 26 | 22.20799 | 5.69 | 1.49782 / 82.5 | element 15 |
| 27 | 150.16612 | 0.4 | air |  |
| 28 | 31.6609 | 1.15 | 1.816 / 46.6 | element 16 |
| 29 | 19.23435 | 8.997 | 1.55332 / 71.7 | element 17 |
| 30 | -57.96347 | 0.2 | air |  |
| 31 | -193.93343 | 1.15 | 1.90265 / 35.7 | element 18 |
| 32 | 26.06045 | 6.185 | 1.59319 / 67.9 | element 19 |
| 33 | -93.12648 | d33 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.9527 | 2.13716E-06 | 1.80496E-09 | 2.3569E-12 |
| 7 | -1.5149 | 6.13782E-06 | -1.61401E-09 | 0 |
| 33 | -4 | 1.14512E-05 | 1.10533E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 27.4 | mm | 0.11 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.131 | mm | 0.152524 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.536 | mm | 0.162144 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.226 | mm | 0.216904 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The terms A6 and A8 were missing in the file. The heading of the table reads "A4 AB AB A10" in the
  text; "AB" stands for A6 and A8.
