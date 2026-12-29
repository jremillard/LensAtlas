# Zoom lens, 8 elements, 39.31 to 151.455 mm, f/4.86 to 12.77

- lens: US6519095B1/example-5
- source: US6519095B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.31 to 151.455
- f_number: 4.86 to 12.77
- half_field_deg: 27.85 to 8.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 3
aspheric surfaces. The focal length is 39.31 to 151.455 mm at f/4.86 to 12.77, with a half field of
27.85 to 8.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.31 | 4.859 | 27.85 | 2.083 | 12.808 | 7.152843 |
| 2 | 69.809 | 7.323 | 16.9 | 9.645 | 7.139 | 22.520487 |
| 3 | 151.455 | 12.766 | 8.1 | 17.737 | 1.777 | 59.923252 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.401 | 3.75 | 1.497 / 81.54 | element 1 |
| 2 | -43.684 | 0.1 | air |  |
| 3 | -47.586 | 1.15 | 1.7725 / 49.6 | element 2 |
| 4 | 73.897 | d4 | air |  |
| 5 | -27.378 | 1 | 1.8061 / 40.92 | element 3 |
| 6 | 143.026 | 1.5 | 1.68893 / 31.07 | element 4 |
| 7 | -48.103 | 1 | air | asphere |
| 8 | infinity | 3 | air | stop |
| 9 | -282.131 | 2.07 | 1.48749 / 70.23 | element 5 |
| 10 | -11.325 | d10 | air |  |
| 11 | -27.436 | 1 | 1.788 / 47.37 | element 6 |
| 12 | -138.706 | 0.1 | air |  |
| 13 | 2626.73 | 2.78 | 1.78472 / 25.68 | element 7, asphere |
| 14 | -37.978 | 3.048 | air |  |
| 15 | -12.246 | 1.12 | 1.7725 / 49.6 | element 8, asphere |
| 16 | -101.546 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 1.2523E-04 | 7.7225E-08 | 1.8848E-08 | 7.1756E-10 |
| 13 | 0 | 1.3151E-05 | 6.6619E-08 | 1.9485E-09 | -3.2093E-11 |
| 15 | 0 | 5.9816E-05 | 5.9791E-07 | -1.4345E-08 | 1.1945E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.31 | mm | 0.157 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.154 | mm | 0.0286 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 69.809 | mm | 0.279 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.521 | mm | 0.0901 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 151.455 | mm | 0.606 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.916 | mm | 0.24 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
