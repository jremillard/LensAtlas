# Zoom lens, 10 elements, 39 to 195 mm, f/3.7 to 12.77

- lens: US5777799A/example-4
- source: US5777799A
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 195
- f_number: 3.7 to 12.77
- half_field_deg: 28.45 to 6.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-lens-group zoom lens system having a
zoom ratio exceeding 3.5". It has 10 elements and 5 aspheric surfaces. The focal length is 39 to 195
mm at f/3.7 to 12.77, with a half field of 28.45 to 6.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 39 | 3.7 | 28.445 | 4 | 17.97 | 9.848975 |
| 2 | 87 | 6.81 | 13.46 | 14.54 | 7.59 | 40.846936 |
| 3 | 195 | 12.77 | 6.265 | 22.38 | 1 | 103.851053 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.582 | 1.2 | 1.834 / 37.17 | element 1 |
| 2 | 22.806 | 4.05 | 1.54814 / 45.78 | element 2 |
| 3 | -34.307 | 0.2 | air |  |
| 4 | 28.254 | 4.05 | 1.51742 / 52.42 | element 3 |
| 5 | -36.587 | d5 | air |  |
| 6 | infinity | 1.5 | air | stop |
| 7 | -17.477 | 1.2 | 1.7725 / 49.6 | element 4, asphere |
| 8 | 15.261 | 4.15 | 1.72825 / 28.46 | element 5 |
| 9 | -31.063 | 0.2 | air |  |
| 10 | 76.964 | 4.16 | 1.56384 / 60.7 | element 6, asphere |
| 11 | -26.479 | 0.8 | air | asphere |
| 12 | -20.613 | 1.2 | 1.80518 / 25.43 | element 7 |
| 13 | 34.024 | 3.98 | 1.6968 / 55.53 | element 8 |
| 14 | -14.224 | d14 | air |  |
| 15 | -56.86 | 3.85 | 1.80518 / 25.43 | element 9, asphere |
| 16 | -23.307 | 2.95 | air |  |
| 17 | -12.861 | 1.85 | 1.72916 / 54.68 | element 10, asphere |
| 18 | 71.092 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 3.7238E-07 | -2.4579E-09 | 4.325E-09 | 3.4388E-10 |
| 10 | -3.6504 | -4.1257E-05 | 2.5468E-06 | -9.4561E-08 | -1.0409E-10 |
| 11 | -0.1619 | 1.3645E-05 | 3.5216E-06 | -1.3813E-07 | 9.4317E-10 |
| 15 | 0.6328 | 2.5792E-05 | -1.4904E-07 | -8.2126E-11 | 0 |
| 17 | -0.8135 | -3.7173E-05 | 3.9274E-07 | -6.4019E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.84 | mm | 0.0394 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 87 | mm | 0.348 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.82 | mm | 0.163 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 103.68 | mm | 0.415 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
