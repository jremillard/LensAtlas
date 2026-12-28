# Zoom lens, 14 elements, 8.15 to 24.57 mm, f/4.08

- lens: US11221463B2/example-8
- source: US11221463B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.15 to 24.57
- f_number: 4.08
- half_field_deg: 57.73 to 23.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 14 elements and 6 aspheric surfaces. The focal length is 8.15 to 24.57 mm at f/4.08,
with a half field of 57.73 to 23.46 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 | d21 |
|---|---|---|---|---|---|---|
| 1 | 8.15 | 4.08 | 57.725 | 24.47 | 23.01 | 1 |
| 2 | 14.15 | 4.08 | 38.525 | 8.6 | 10.12 | 14.51 |
| 3 | 24.57 | 4.08 | 23.46 | 1 | 3.12 | 36.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.92 | 2.4 | 1.62041 / 60.29 | element 1 |
| 2 | 20.605 | 5 | air |  |
| 3 | 27.657 | 2.5 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 12.005 | 11.13 | air | asphere |
| 5 | -31.084 | 1.8 | 1.437 / 95.1 | element 3 |
| 6 | 50.401 | 2.93 | 1.90043 / 37.37 | element 4 |
| 7 | -171.106 | d7 | air |  |
| 8 | 32.943 | 4.8 | 1.51742 / 52.43 | element 5 |
| 9 | -25.225 | 0.79 | 1.883 / 40.76 | element 6 |
| 10 | -89.573 | 3.3 | 1.6727 / 32.1 | element 7 |
| 11 | -72.117 | d11 | air |  |
| 12 | infinity | 1.3 | air | stop |
| 13 | 16.258 | 6.27 | 1.497 / 81.54 | element 8, asphere |
| 14 | -355.891 | 2.21 | air | asphere |
| 15 | 1406.028 | 1.88 | 1.43875 / 94.66 | element 9 |
| 16 | -46.077 | 2.74 | air |  |
| 17 | 362.878 | 0.9 | 1.8061 / 40.92 | element 10 |
| 18 | 11.398 | 3.09 | 1.497 / 81.61 | element 11 |
| 19 | 44.995 | 0.74 | air |  |
| 20 | 335.744 | 2.31 | 1.54072 / 47.23 | element 12 |
| 21 | -35.214 | d21 | air |  |
| 22 | 127.093 | 4.8 | 1.4971 / 81.56 | element 13, asphere |
| 23 | -21.252 | 1 | air | asphere |
| 24 | -107.974 | 1.5 | 2.001 / 29.13 | element 14 |
| 25 | 203.62 | 14.56 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.15842E-05 | -6.0187E-09 | 2.26869E-15 |
| 4 | -0.82 | -2.95216E-05 | -6.2316E-08 | -1.51016E-13 |
| 13 | 0 | -8.67423E-06 | 3.68045E-08 | -1.97992E-10 |
| 14 | 0 | 3.9311E-05 | 3.52998E-08 | -3.5165E-12 |
| 22 | 0 | -2.5E-05 | -1.33516E-08 | 0 |
| 23 | 0 | 2.12952E-05 | -2.60853E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.15 | mm | 0.0326 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.725 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 14.15 | mm | 0.0566 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 24.57 | mm | 0.0983 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
