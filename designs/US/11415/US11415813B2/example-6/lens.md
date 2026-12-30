# Camera lens, 16 elements, 80.01 mm, f/2.9

- lens: US11415813B2/example-6
- source: US11415813B2
- example: Example 6, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 80.01
- f_number: 2.9
- half_field_deg: 15.13
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image capturing
apparatus". It has 16 elements and one aspheric surface. The focal length is 80.01 mm at f/2.9, with
a half field of 15.13 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d11 | d16 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 80.01 | 2.9 | 15.13 | infinity | 2.36 | 12.55 | 15.83 | 6.67 |
| 2 | not given | not given | not given | 96.984 | 12.95 | 1.96 | 1.49 | 21.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 431.764 | 4.15 | 1.92286 / 18.9 | element 1 |
| 2 | -145.639 | 0.3 | air |  |
| 3 | 68.676 | 3.95 | 1.72916 / 54.7 | element 2 |
| 4 | 379.941 | 2.57 | air |  |
| 5 | -157.036 | 1.38 | 1.92286 / 20.9 | element 3 |
| 6 | 50.756 | 2.95 | air |  |
| 7 | 96.198 | 1.48 | 1.92286 / 18.9 | element 4 |
| 8 | 55.437 | 5.02 | 1.72916 / 54.7 | element 5 |
| 9 | -114.3 | 1.32 | air |  |
| 10 | 35.984 | 3.56 | 1.883 / 40.8 | element 6 |
| 11 | 153.148 | d11 | air |  |
| 12 | 1148.973 | 1.14 | 2.001 / 29.1 | element 7 |
| 13 | 33.252 | 2.03 | air |  |
| 14 | -488.085 | 1.35 | 1.91082 / 35.3 | element 8 |
| 15 | 22.472 | 4.1 | 1.92286 / 18.9 | element 9 |
| 16 | -5725.23 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 70.133 | 2.78 | 1.56873 / 63.1 | element 10 |
| 19 | -126.945 | 0.5 | air |  |
| 20 | 62.985 | 5.52 | 1.48749 / 70.2 | element 11 |
| 21 | -19.354 | 1.5 | 1.89286 / 20.4 | element 12 |
| 22 | -28.793 | d22 | air |  |
| 23 | -37.862 | 3.35 | 1.963 / 24.1 | element 13 |
| 24 | -20.215 | 1.2 | 1.48749 / 70.2 | element 14 |
| 25 | 405.417 | 12.67 | air |  |
| 26 | -16.038 | 2 | 1.8 / 29.8 | element 15, asphere |
| 27 | 142.954 | 0.2 | air |  |
| 28 | 58.703 | 8.01 | 1.60311 / 60.6 | element 16 |
| 29 | -39.176 | 13.73 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 26 | 0 | -1.25195E-06 | 2.08996E-08 | 1.6381E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80.01 | mm | 0.32 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.73 | mm | 0.055 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Space behind surface 16: the patent prints only 12.55. At the near setting it must be 1.96,
  because the stop does not move: then d11 + d16 stays 14.91, as d17 + d22 stays 22.50, and the
  magnification becomes -1.00 as printed.
- Object distance of position 2: not printed. It is calculated, so that the image stands at the
  printed 13.73.
