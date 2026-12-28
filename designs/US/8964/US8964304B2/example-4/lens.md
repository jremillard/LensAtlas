# Zoom lens, 7 elements, 4.52 to 65.5 mm, f/3.18 to 6.17

- lens: US8964304B2/example-4
- source: US8964304B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.52 to 65.5
- f_number: 3.18 to 6.17
- half_field_deg: 35.75 to 3.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 7 elements and 7 aspheric surfaces. The focal length is 4.52 to 65.5 mm at
f/3.18 to 6.17, with a half field of 35.75 to 3.39 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.52 | 3.18 | 35.75 | 1.21 | 22.93 | 4.62 | 5.76 |
| 2 | 7.64 | 3.7 | 26.9 | 5.01 | 13.82 | 6.32 | 7 |
| 3 | 32.11 | 5.09 | 6.88 | 23.37 | 1.81 | 9.99 | 12.52 |
| 4 | 65.5 | 6.17 | 3.39 | 31.51 | 0.45 | 21.46 | 5.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.468 | 0.4 | 2.04821 / 21.4 | element 1 |
| 2 | 19.463 | 2.96 | 1.883 / 40.8 | element 2 |
| 3 | 124.274 | d3 | air |  |
| 4 | -40.878 | 0.3 | 1.72903 / 54 | element 3, asphere |
| 5 | 5.355 | 1.88 | air | asphere |
| 6 | 7.935 | 1.52 | 2.00178 / 19.3 | element 4 |
| 7 | 10.87 | d7 | air | asphere |
| 8 | 4.846 | 1.26 | 1.55332 / 71.7 | element 5, asphere |
| 9 | -41.513 | 0.73 | air | asphere |
| 10 | 5.228 | 0.5 | 1.92286 / 20.9 | element 6 |
| 11 | 3.593 | 0.6 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 11.302 | 1.33 | 1.55332 / 71.7 | element 7, asphere |
| 14 | 224.664 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 0 | 0 | 1.93402E-06 | -2.15151E-08 | 7.90288E-11 | 0 |
| 5 | -0.612339 | -2.05229E-04 | 5.54156E-04 | -1.17294E-04 | 5.81813E-06 | 1.42003E-07 | -2.59431E-09 | 9.25837E-11 |
| 7 | 0.509956 | 0 | -1.43755E-04 | 0 | 8.99152E-06 | -1.48617E-07 | 0 | 0 |
| 8 | -0.946213 | 0 | -7.91132E-05 | 0 | -2.68622E-05 | -3.8381E-06 | -2.25872E-06 | 0 |
| 9 | 0 | 0 | -4.11085E-04 | 0 | 2.69388E-05 | -2.71779E-05 | 0 | 0 |
| 13 | -3.56709 | -1.3086E-04 | 2.25243E-04 | 0 | -2.32025E-06 | 3.13733E-08 | 0 | 0 |
| 14 | 0 | 0 | -9.47252E-05 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.52 | mm | 0.0181 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.62 | mm | 0.0265 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 7.64 | mm | 0.0306 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.86 | mm | 0.0314 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 32.11 | mm | 0.128 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.37 | mm | 0.0535 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 65.5 | mm | 0.262 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 6.47 | mm | 0.0328 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
