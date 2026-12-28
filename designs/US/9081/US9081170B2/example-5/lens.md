# Zoom lens, 14 elements, 3.8 to 38 mm, f/1.8 to 3

- lens: US9081170B2/example-5
- source: US9081170B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.8 to 38
- f_number: 1.8 to 3
- half_field_deg: 38.29 to 4.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 4 aspheric surfaces. The focal length is 3.8 to 38 mm at
f/1.8 to 3, with a half field of 38.29 to 4.51 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.8 | 1.8 | 38.29 | 0.75 | 20.5 | 6.99 | 1 | 3.44 | 2.63 |
| 2 | 9.19 | 2.7 | 18.09 | 9.38 | 11.87 | 4.37 | 3.61 | 4.98 | 1.1 |
| 3 | 38 | 3 | 4.51 | 20.25 | 1 | 0.85 | 7.14 | 3.53 | 2.54 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.252 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 28.235 | 3.69 | 1.60311 / 60.6 | element 2 |
| 3 | -421.23 | 0.15 | air |  |
| 4 | 25.162 | 2.36 | 1.7725 / 49.6 | element 3 |
| 5 | 80.633 | d5 | air |  |
| 6 | -256.896 | 0.6 | 1.85135 / 40.1 | element 4 |
| 7 | 6.697 | 2.98 | air | asphere |
| 8 | -15.481 | 0.5 | 1.713 / 53.9 | element 5 |
| 9 | 44.791 | 0.45 | air |  |
| 10 | 19.628 | 1.27 | 1.95906 / 17.5 | element 6 |
| 11 | -785.96 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 8.711 | 3.24 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -24.414 | 1.83 | air | asphere |
| 15 | 43.414 | 0.55 | 1.80518 / 25.4 | element 8 |
| 16 | 7.625 | 0.42 | air |  |
| 17 | 9.549 | 2.77 | 1.59282 / 68.6 | element 9 |
| 18 | -14.997 | d18 | air |  |
| 19 | -91.684 | 0.6 | 1.804 / 46.6 | element 10 |
| 20 | 7.561 | 0.86 | 1.95906 / 17.5 | element 11 |
| 21 | 10.629 | d21 | air |  |
| 22 | 10.009 | 0.5 | 2.00272 / 19.3 | element 12 |
| 23 | 6.053 | 3.48 | 1.804 / 46.6 | element 13 |
| 24 | -32.19 | d24 | air |  |
| 25 | -7.288 | 0.7 | 1.68893 / 31.1 | element 14, asphere |
| 26 | -9.804 | 0.7 | air |  |
| 27 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -0.244751 | -5.41742E-06 | 1.9785E-06 | -2.30153E-09 |
| 13 | 0.0659512 | -1.47161E-04 | 9.78187E-07 | -9.44541E-09 |
| 14 | -0.94093 | 2.5877E-04 | 7.41386E-07 | 0 |
| 25 | -0.754322 | 2.90418E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.89 | mm | 0.00756 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.29 deg, position 1 | 2.55 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.19 | mm | 0.0368 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.89 | mm | 0.00756 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 38 | mm | 0.152 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.89 | mm | 0.019 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
