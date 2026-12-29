# Zoom lens, 12 elements, 14.55 to 140.01 mm, f/3.6 to 4.41

- lens: US6483648B1/example-10
- source: US6483648B1
- example: Example 10, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.55 to 140.01
- f_number: 3.6 to 4.41
- half_field_deg: 36.85 to 4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 14.55 to 140.01 mm at f/3.6 to 4.41, with a half field of
36.85 to 4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.55 | 3.6 | 36.85 | 0.778 | 23.682 | 7.181 | 12.118 | 28.650302 |
| 2 | 46.77 | 4.151 | 12.05 | 22.603 | 6.989 | 13.277 | 3.325 | 50.382984 |
| 3 | 140.01 | 4.412 | 4 | 45.158 | 0.1 | 21.412 | 0.1 | 50.957893 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.148 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 58.919 | 8.6 | 1.603 / 65.44 | element 2 |
| 3 | -485.689 | 0.1 | air |  |
| 4 | 51.466 | 5 | 1.497 / 81.54 | element 3 |
| 5 | 154.194 | d5 | air |  |
| 6 | 181.666 | 0.85 | 1.801 / 34.97 | element 4, asphere |
| 7 | 17.71 | 5.989 | air |  |
| 8 | -35.508 | 0.85 | 1.67003 / 47.23 | element 5, asphere |
| 9 | 19.375 | 0.1 | air |  |
| 10 | 19.051 | 4.7 | 1.84666 / 23.78 | element 6 |
| 11 | -46.161 | 1.83 | air |  |
| 12 | -17.851 | 0.75 | 1.741 / 52.64 | element 7 |
| 13 | -234.238 | d13 | air |  |
| 14 | infinity | 1.021 | air | stop |
| 15 | 27.177 | 3.75 | 1.48749 / 70.23 | element 8, asphere |
| 16 | -27.602 | d16 | air |  |
| 17 | -50.167 | 0.65 | 1.7725 / 49.6 | element 9 |
| 18 | 131.563 | d18 | air |  |
| 19 | 94.372 | 4.115 | 1.497 / 81.54 | element 10 |
| 20 | -15.23 | 0.6 | 1.80518 / 25.42 | element 11 |
| 21 | -23.459 | 10.508 | air |  |
| 22 | 43.472 | 5.483 | 1.60311 / 60.64 | element 12, asphere |
| 23 | -511.216 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.1577E-05 | 2.5463E-08 | 8.1116E-11 | 0 |
| 8 | 0 | -4.4549E-06 | -9.637E-08 | -1.2314E-09 | 1.2357E-11 |
| 15 | 0 | -2.7369E-05 | 1.2966E-08 | 4.7574E-10 | -4.451E-12 |
| 22 | 0 | 1.0579E-05 | 1.8428E-08 | 3.1382E-10 | -1.4942E-13 |
| 23 | 0 | 1.6674E-05 | 1.5129E-08 | 4.1935E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.55 | mm | 0.0582 | printed | lens table of Example 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 28.65 | mm | 0.115 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 46.77 | mm | 0.187 | printed | lens table of Example 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.381 | mm | 0.202 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 140.01 | mm | 0.56 | printed | lens table of Example 10 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.955 | mm | 0.204 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
