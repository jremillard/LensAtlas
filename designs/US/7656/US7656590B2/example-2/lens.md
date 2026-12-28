# Zoom lens, 7 elements, 7.78 to 22.42 mm, f/2.88 to 5.51

- lens: US7656590B2/example-2
- source: US7656590B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.78 to 22.42
- f_number: 2.88 to 5.51
- half_field_deg: 31.67 to 11.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 7.78 to 22.42 mm at f/2.88 to 5.51, with a
half field of 31.67 to 11.44 degrees. The table gives 5 positions.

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
| 1 | 7.78 | 2.88 | 31.67 | 14.57 | 1.58 | 2.21 | 3.83 |
| 2 | 10.35 | 3.44 | 24.04 | 10.9 | 4.35 | 2.93 | 3 |
| 3 | 13.4 | 4 | 18.76 | 7.6 | 7.94 | 2.24 | 2.55 |
| 4 | 18 | 4.84 | 14.105 | 4.66 | 10.8 | 3.3 | 2.09 |
| 5 | 22.42 | 5.51 | 11.44 | 2.38 | 14.07 | 3.27 | 2.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.217 | 0.7 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 24.136 | 0.65 | 1.63494 / 23.22 | element 2, asphere |
| 3 | 72.792 | d3 | air | asphere |
| 4 | infinity | 0 | air | stop |
| 5 | 4.961 | 1.54 | 1.8208 / 42.71 | element 3, asphere |
| 6 | -89.208 | 0.15 | air | asphere |
| 7 | 11.451 | 1 | 1.883 / 40.76 | element 4 |
| 8 | 142.631 | 0.51 | 1.80518 / 25.42 | element 5 |
| 9 | 3.372 | d9 | air |  |
| 10 | 29.312 | 0.8 | 1.52542 / 55.78 | element 6 |
| 11 | 21.393 | d11 | air | asphere |
| 12 | 49.315 | 2.47 | 1.52542 / 55.78 | element 7 |
| 13 | -8.54 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.777 | 4.38487E-04 | 1.16381E-05 | -3.29372E-07 | 4.18427E-09 |
| 2 | -3.418 | 5.12543E-04 | -3.82583E-06 | 0 | 0 |
| 3 | 26.883 | 1.65598E-04 | 1.414E-05 | -3.80117E-07 | 3.81175E-09 |
| 5 | 0.348 | -8.05884E-04 | -5.80311E-05 | 2.1895E-06 | 0 |
| 6 | 0 | 6.47271E-04 | -5.81071E-05 | 7.29418E-06 | -3.29262E-08 |
| 11 | 0 | 1.33935E-04 | -1.96248E-05 | 4.60497E-07 | -6.31473E-09 |
| 13 | -0.391 | 2.5905E-04 | 2.68519E-06 | 6.96644E-08 | -4.04915E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.78 | mm | 0.0311 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.67 deg, position 1 | 4.55 | mm | 0.091 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.48 | mm | 0.0219 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 10.35 | mm | 0.0414 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.04 deg, position 2 | 4.55 | mm | 0.091 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.65 | mm | 0.0186 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 13.4 | mm | 0.0536 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 18.76 deg, position 3 | 4.55 | mm | 0.091 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 18 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 14.105 deg, position 4 | 4.55 | mm | 0.091 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 3.74 | mm | 0.015 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 22.42 | mm | 0.0897 | printed | TABLE-US-00002 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 11.44 deg, position 5 | 4.55 | mm | 0.091 | printed | TABLE-US-00002 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.04 | mm | 0.0162 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions, number of
  surfaces.
- **Doubtful values** `bf_2` (calculated 4.626), `bf_4` (calculated 3.69912), `bf_5` (calculated
  3.98483): printed BF equals the table spaces with plates as thickness/index; the paraxial focus of
  the rounded data is shorter.
