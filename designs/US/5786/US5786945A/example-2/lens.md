# Zoom lens, 5 elements, 39.06 to 69.08 mm, f/6 to 10.27

- lens: US5786945A/example-2
- source: US5786945A
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.06 to 69.08
- f_number: 6 to 10.27
- half_field_deg: 28.33 to 17.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 39.06 to 69.08 mm at f/6 to 10.27, with a half field of 28.33
to 17.48 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39.06 | 6 | 28.33 | 13.434 | 6.217158 |
| 2 | 51.54 | 7.92 | 22.72 | 6.705 | 20.331959 |
| 3 | 69.08 | 10.27 | 17.48 | 1.358 | 40.166347 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.287 | 1.8786 | 1.53256 / 45.91 | element 1 |
| 2 | 21.6526 | 2.0169 | air |  |
| 3 | -192.5812 | 1.1521 | 1.58423 / 30.49 | element 2, asphere |
| 4 | 19.6616 | 4.4237 | air |  |
| 5 | 36.6235 | 2.9779 | 1.49241 / 57.66 | element 3 |
| 6 | -14.6878 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -52.7977 | 3.6586 | 1.49241 / 57.66 | element 4, asphere |
| 9 | -55 | 7.6922 | air |  |
| 10 | -11.0746 | 1.9348 | 1.49241 / 57.66 | element 5 |
| 11 | -31.0748 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -9.9806E-05 | -5.63E-07 | 1.0296E-08 | -8.7238E-11 |
| 8 | 0 | 4.3924E-05 | 1.3047E-07 | 2.7814E-09 | -9.8672E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.06 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.216 | mm | 0.0249 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 51.54 | mm | 0.206 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.33 | mm | 0.0813 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 69.08 | mm | 0.276 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.167 | mm | 0.161 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
