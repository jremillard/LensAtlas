# Zoom lens, 18 elements, 18.5 to 105 mm, f/3.52 to 5.74

- lens: US8238039B2/example-3
- source: US8238039B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 105
- f_number: 3.52 to 5.74
- half_field_deg: 39.13 to 7.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus
equipped with the variable power optical system, and method for manufacturing variable power optical
system". It has 18 elements and 3 aspheric surfaces. The focal length is 18.5 to 105 mm at f/3.52 to
5.74, with a half field of 39.13 to 7.62 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.52 | 39.13 | 2.098 | 27.305 | 6.951 | 38.01658 |
| 2 | 65 | 5.13 | 12.165 | 28.005 | 6.199 | 2.079 | 69.944286 |
| 3 | 105 | 5.74 | 7.62 | 39.057 | 1.8 | 1.45 | 81.06206 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.7329 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 68.5573 | 6.5591 | 1.48749 / 70.23 | element 2 |
| 3 | -633.6719 | 0.1 | air |  |
| 4 | 53.4321 | 5.1596 | 1.658441 / 50.88 | element 3 |
| 5 | 189.7811 | d5 | air |  |
| 6 | 182.9094 | 0.15 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 103.7413 | 1.2 | 1.804 / 46.57 | element 5 |
| 8 | 14.5151 | 6.9532 | air |  |
| 9 | -31.1324 | 1 | 1.804398 / 39.58 | element 6 |
| 10 | 49.3719 | 0.1 | air |  |
| 11 | 35 | 4.2243 | 1.84666 / 23.78 | element 7 |
| 12 | -32.7363 | 1.0764 | air |  |
| 13 | -20.5005 | 1 | 1.788 / 47.38 | element 8 |
| 14 | -44.0388 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 40.834 | 2.7262 | 1.516798 / 64.19 | element 9 |
| 17 | -38.4648 | 0.1 | air |  |
| 18 | 27.3585 | 3.2934 | 1.497 / 81.61 | element 10 |
| 19 | -32.0272 | 1 | 1.85026 / 32.35 | element 11 |
| 20 | -179.9291 | 3 | air |  |
| 21 | -35.4208 | 0.1 | 1.55389 / 38.09 | element 12, asphere |
| 22 | -35.7415 | 1 | 1.5168 / 64.1 | element 13 |
| 23 | 32.9221 | 1.5617 | 1.84666 / 23.78 | element 14 |
| 24 | 45.6074 | 1.5 | air |  |
| 25 | infinity | d25 | air |  |
| 26 | 162.6073 | 3.2 | 1.51612 / 64.03 | element 15, asphere |
| 27 | -34.1598 | 0.5 | air |  |
| 28 | 90 | 2.9026 | 1.563839 / 60.67 | element 16 |
| 29 | -53.8564 | 1.3 | 1.85026 / 32.35 | element 17 |
| 30 | 61.1613 | 1.3249 | air |  |
| 31 | -309.5498 | 3.6147 | 1.48749 / 70.41 | element 18 |
| 32 | -25.183 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.6583E-05 | -3.4315E-08 | 5.6539E-11 | 1.1203E-13 |
| 21 | 7.3238 | 3.2157E-05 | 7.3537E-08 | 5.5691E-10 | 0 |
| 26 | 18.1791 | -3.0045E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.017 | mm | 0.152 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 69.944 | mm | 0.28 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.062 | mm | 0.324 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
