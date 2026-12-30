# Zoom lens, 15 elements, 46.103 to 244.329 mm, f/4.505 to 5.8

- lens: US9720214B2/example-4
- source: US9720214B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.103 to 244.329
- f_number: 4.505 to 5.8
- half_field_deg: 13.202 to 2.534
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens system, imaging optical device, and
digital apparatus". It has 15 elements and 4 aspheric surfaces. The focal length is 46.103 to
244.329 mm at f/4.505 to 5.8, with a half field of 13.202 to 2.534 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 46.103 | 4.505 | 13.202 | 1.813 | 23.958 | 15.362 | 4.953 | 22.074274 |
| 2 | 103.642 | 5.291 | 5.957 | 40.834 | 6.963 | 12.066 | 9.043 | 19.33153 |
| 3 | 244.329 | 5.8 | 2.534 | 59.661 | 2.848 | 1.997 | 8.692 | 46.03699 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.998 | 3.414 | 1.48749 / 70.44 | element 1 |
| 2 | -5459.942 | 0.2 | air |  |
| 3 | 51.155 | 1.2 | 1.84666 / 23.78 | element 2 |
| 4 | 40.467 | 5.934 | 1.497 / 81.61 | element 3 |
| 5 | 248.247 | d5 | air |  |
| 6 | 232.973 | 0.8 | 1.83481 / 42.72 | element 4 |
| 7 | 15.545 | 2.074 | air |  |
| 8 | 17.348 | 1.769 | 1.84666 / 23.78 | element 5 |
| 9 | 30.649 | d9 | air |  |
| 10 | infinity | 3.435 | air | stop |
| 11 | -61.6 | 0.81 | 1.834 / 37.34 | element 6 |
| 12 | 19.515 | 2.205 | 1.84666 / 23.78 | element 7 |
| 13 | 93.272 | 2 | air |  |
| 14 | 20.071 | 3.637 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -116.454 | 4.759 | air | asphere |
| 16 | 139.565 | 0.8 | 1.90366 / 31.31 | element 9 |
| 17 | 19.475 | 4.01 | 1.497 / 81.61 | element 10 |
| 18 | -32.816 | 0.2 | air |  |
| 19 | 71.326 | 2.941 | 1.497 / 81.61 | element 11 |
| 20 | -26.177 | d20 | air |  |
| 21 | 119.311 | 1.739 | 1.84666 / 23.78 | element 12 |
| 22 | -46.36 | 0.81 | 1.72916 / 54.67 | element 13 |
| 23 | 16.944 | d23 | air |  |
| 24 | 77.813 | 1.316 | 1.58313 / 59.38 | element 14, asphere |
| 25 | -904.632 | 1.763 | air | asphere |
| 26 | -30.815 | 0.8 | 1.72916 / 54.67 | element 15 |
| 27 | -83.899 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -1.2048E-05 | 1.1531E-08 | 3.8744e-10 | -2.2519e-11 |
| 15 | 0 | 3.4169E-05 | 3.9983E-08 | -1.1505e-10 | -2.1406e-11 |
| 24 | 0 | 5.4446E-05 | -9.1726E-08 | -4.0074e-09 | -1.2023e-10 |
| 25 | 0 | 4.3505E-05 | 1.5019E-07 | -1.1038e-08 | -5.5498e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.103 | mm | 0.184 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.079 | mm | 0.0883 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 103.642 | mm | 0.415 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 244.329 | mm | 0.977 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
