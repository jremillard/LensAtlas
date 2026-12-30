# Zoom lens, 18 elements, 4.21 to 166.22 mm, f/1.65 to 4.94

- lens: US11391932B2/example-5
- source: US11391932B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.21 to 166.22
- f_number: 1.65 to 4.94
- half_field_deg: 37.24 to 1.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 18 elements and 2 aspheric surfaces. The focal length is 4.21 to 166.22 mm at
f/1.65 to 4.94, with a half field of 37.24 to 1.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.075 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d17 | d18 | d29 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.21 | 1.65 | 37.24 | 0.59 | 50.42 | 7.71 | 3.39 | 2.05 | 5.394652 |
| 2 | 44.96 | 3 | 4.07 | 40.47 | 10.53 | 2.67 | 7.8 | 2.69 | 5.389126 |
| 3 | 166.22 | 4.94 | 1.1 | 49.23 | 1.78 | 1.38 | 2.48 | 9.29 | 5.362105 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.493 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 66.96 | 2.6 | air |  |
| 3 | 148.35 | 1.6 | 1.7725 / 49.6 | element 2 |
| 4 | 34.736 | 8.63 | 1.497 / 81.5 | element 3 |
| 5 | -311.495 | 0.15 | air |  |
| 6 | 45.306 | 5.61 | 1.497 / 81.5 | element 4 |
| 7 | -2267.302 | 0.1 | air |  |
| 8 | 51.929 | 4.76 | 1.497 / 81.5 | element 5 |
| 9 | -341.108 | d9 | air |  |
| 10 | 377.256 | 0.8 | 1.7725 / 49.6 | element 6 |
| 11 | 9.158 | 3.88 | air |  |
| 12 | -79.308 | 0.6 | 1.7725 / 49.6 | element 7 |
| 13 | 31.205 | 2.3 | air |  |
| 14 | -18.86 | 0.6 | 1.6968 / 55.5 | element 8 |
| 15 | 99.424 | 0.15 | air |  |
| 16 | 34.807 | 2.81 | 1.85478 / 24.8 | element 9 |
| 17 | -30.128 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 10.99 | 5.32 | 1.497 / 81.5 | element 10, asphere |
| 20 | 62.301 | 0.1 | air | asphere |
| 21 | 23.374 | 3.53 | 1.497 / 81.5 | element 11 |
| 22 | -48.421 | 1.88 | air |  |
| 23 | 566.73 | 0.7 | 1.83481 / 42.7 | element 12 |
| 24 | 11.262 | 0.49 | air |  |
| 25 | 14.183 | 0.6 | 1.83481 / 42.7 | element 13 |
| 26 | 7.951 | 4.65 | 1.497 / 81.5 | element 14 |
| 27 | -26.065 | 0.14 | air |  |
| 28 | 9.361 | 2.32 | 1.497 / 81.5 | element 15 |
| 29 | 48.003 | d29 | air |  |
| 30 | -569.264 | 0.78 | 1.95906 / 17.5 | element 16 |
| 31 | -23.698 | 0.4 | 1.91082 / 35.3 | element 17 |
| 32 | 7.369 | d32 | air |  |
| 33 | 10.978 | 2.89 | 1.497 / 81.5 | element 18 |
| 34 | -14.977 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -0.998413 | 5.10413E-05 | 1.58229E-07 | 8.6147E-10 |
| 20 | 0 | 6.03316E-05 | 1.20789E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.21 | mm | 0.0168 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.38 | mm | 0.0215 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 44.96 | mm | 0.18 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.38 | mm | 0.0225 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 166.22 | mm | 0.665 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.38 | mm | 0.0831 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
