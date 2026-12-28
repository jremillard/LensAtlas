# Zoom lens, 9 elements, 5.12 to 48.93 mm, f/3.21 to 6

- lens: US7800833B2/example-6
- source: US7800833B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 48.93
- f_number: 3.21 to 6
- half_field_deg: 39.99 to 4.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Electronic imaging apparatus". It has 9
elements and 8 aspheric surfaces. The focal length is 5.12 to 48.93 mm at f/3.21 to 6, with a half
field of 39.99 to 4.52 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 3.21 | 39.99 | 0.18 | 16.03 | 2.97 | 3.9 |
| 2 | 15.83 | 4.92 | 13.44 | 8.37 | 8.55 | 11.62 | 3.62 |
| 3 | 48.93 | 6 | 4.52 | 16.2 | 1.75 | 16.62 | 3.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.846 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 16.766 | 0.1 | air |  |
| 3 | 16.944 | 3.62 | 1.61881 / 63.85 | element 2 |
| 4 | -97.907 | d4 | air | asphere |
| 5 | -77.096 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 7.139 | 2.58 | air | asphere |
| 7 | -210.704 | 1.63 | 2.10225 / 16.79 | element 4 |
| 8 | -18.613 | 0.8 | 1.83481 / 42.71 | element 5 |
| 9 | 54.391 | d9 | air | asphere |
| 10 | infinity | 0.3 | air | stop |
| 11 | 5.591 | 2.49 | 1.6935 / 53.21 | element 6, asphere |
| 12 | -19.444 | 0.08 | air | asphere |
| 13 | 5.57 | 1.46 | 1.497 / 81.54 | element 7 |
| 14 | 36.999 | 0.71 | 2.0033 / 28.27 | element 8 |
| 15 | 3.573 | d15 | air |  |
| 16 | 32.909 | 3 | 1.7433 / 49.33 | element 9, asphere |
| 17 | -14.495 | d17 | air | asphere |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.11417E-05 | 4.77301E-09 | -1.76384E-10 | 5.67505E-13 |
| 5 | 9.178 | 8.69795E-05 | -1.63148E-06 | 8.03659E-09 | -1.24224E-11 |
| 6 | 0.265 | 1.50147E-04 | 7.13726E-06 | -8.18039E-08 | -8.5645E-09 |
| 9 | -1.493 | -3.0542E-04 | -3.72321E-06 | 1.95408E-07 | -4.53534E-09 |
| 11 | 0.822 | -1.07795E-03 | -3.09591E-05 | -1.21284E-06 | 1.00402E-08 |
| 12 | -3.118 | 4.44583E-04 | 4.62513E-06 | -3.41403E-07 | 2.10091E-07 |
| 16 | 0 | 3.25824E-05 | 4.25516E-07 | 0 | 0 |
| 17 | 0 | 1.37067E-04 | -4.13492E-06 | 7.46073E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.99 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 15.83 | mm | 0.0633 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.06 | mm | 0.0202 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 48.93 | mm | 0.196 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.68 | mm | 0.0245 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 5.0128): printed BF 5.06 is about the table spaces; the
  paraxial focus of the rounded data is 5.013.
- **Doubtful value** `bf_3` (calculated 4.60065): printed BF 4.68 is about the table spaces; the
  paraxial focus of the rounded data is 4.601.
