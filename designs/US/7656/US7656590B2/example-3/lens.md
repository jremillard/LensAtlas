# Zoom lens, 7 elements, 8.02 to 13.4 mm, f/2.88 to 3.92

- lens: US7656590B2/example-3
- source: US7656590B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.02 to 13.4
- f_number: 2.88 to 3.92
- half_field_deg: 30.86 to 18.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 8.02 to 13.4 mm at f/2.88 to 3.92, with a half
field of 30.86 to 18.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 8.02 | 2.88 | 30.86 | 14.45 | 1.49 | 2.41 | 3.79 |
| 2 | 10.35 | 3.36 | 24.035 | 10.94 | 3.95 | 3.02 | 3.14 |
| 3 | 13.4 | 3.92 | 18.77 | 7.63 | 7.76 | 2.23 | 2.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.249 | 0.7 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 23.234 | 0.57 | 1.63494 / 23.22 | element 2, asphere |
| 3 | 86.974 | d3 | air | asphere |
| 4 | infinity | 0 | air | stop |
| 5 | 5.042 | 1.49 | 1.83481 / 42.71 | element 3, asphere |
| 6 | -86.33 | 0.15 | air | asphere |
| 7 | 12.427 | 1.02 | 1.883 / 40.76 | element 4 |
| 8 | 509.464 | 0.55 | 1.80518 / 25.42 | element 5 |
| 9 | 3.426 | d9 | air |  |
| 10 | 25.791 | 0.8 | 1.52542 / 55.78 | element 6 |
| 11 | 20.006 | d11 | air | asphere |
| 12 | 35.484 | 2.6 | 1.52542 / 55.78 | element 7 |
| 13 | -9.171 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.687 | 5.38597E-04 | 4.61021E-06 | -1.84142E-07 | 2.94944E-09 |
| 2 | -2.81 | 3.98204E-04 | -4.78082E-06 | 0 | 0 |
| 3 | 19.023 | 2.584E-04 | 6.91398E-06 | -2.61693E-07 | 3.3072E-09 |
| 5 | -0.334 | -8.96571E-05 | -3.54061E-05 | 2.97005E-06 | 0 |
| 6 | 0 | 6.29371E-04 | -6.76395E-05 | 7.12232E-06 | -1.56331E-07 |
| 11 | 0 | 2.01335E-05 | -1.19486E-05 | 2.65168E-07 | -3.91123E-09 |
| 13 | -1.321 | 2.34507E-04 | -5.97599E-06 | 2.24954E-07 | -1.9717E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.02 | mm | 0.0321 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.44 | mm | 0.0218 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.86 deg, position 1 | 4.55 | mm | 0.091 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.35 | mm | 0.0414 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.79 | mm | 0.0192 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 13.4 | mm | 0.0536 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 5.41037), `bf_2` (calculated 4.74878), `bf_3` (calculated 4.24468). The patent means
  something else, or the number was misread.
