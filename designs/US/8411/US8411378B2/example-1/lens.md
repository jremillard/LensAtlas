# Zoom lens, 11 elements, 6.06 to 23.5 mm, f/1.85 to 3.74

- lens: US8411378B2/example-1
- source: US8411378B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.06 to 23.5
- f_number: 1.85 to 3.74
- half_field_deg: 39.33 to 11.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 5 aspheric surfaces. The focal length is 6.06 to 23.5 mm at
f/1.85 to 3.74, with a half field of 39.33 to 11.02 degrees. The table gives 5 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d18 |
|---|---|---|---|---|---|---|
| 1 | 6.06 | 1.85 | 39.33 | 30.23 | 4.64 | 3.66 |
| 2 | 8.5 | 2.04 | 29.29 | 17.56 | 6.36 | 4.88 |
| 3 | 11.9 | 2.35 | 21.49 | 9.28 | 10.38 | 5.82 |
| 4 | 16.7 | 2.76 | 15.565 | 2.94 | 16.01 | 7.73 |
| 5 | 23.5 | 3.74 | 11.015 | 1.73 | 30.91 | 3.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.291 | 1.3 | 1.6935 / 53.21 | element 1 |
| 2 | 11.457 | 4.65 | air | asphere |
| 3 | -91.23 | 1.2 | 1.883 / 40.76 | element 2 |
| 4 | 16.522 | 2.89 | air |  |
| 5 | 23.937 | 2.5 | 2.00069 / 25.46 | element 3 |
| 6 | 156.171 | d6 | air |  |
| 7 | infinity | 0.34 | air | stop |
| 8 | 14.471 | 2.02 | 1.7432 / 49.34 | element 4, asphere |
| 9 | 113.908 | 0.1 | air | asphere |
| 10 | 8.37 | 2.6 | 1.7725 / 49.6 | element 5 |
| 11 | 16.442 | 0.8 | 1.7847 / 26.29 | element 6 |
| 12 | 6.111 | 1.98 | air |  |
| 13 | -140.383 | 0.7 | 1.60342 / 38.03 | element 7 |
| 14 | 14.17 | 2.39 | 1.51633 / 64.14 | element 8 |
| 15 | -17.56 | d15 | air | asphere |
| 16 | 26.031 | 2.9 | 1.72916 / 54.68 | element 9 |
| 17 | -19.182 | 0.7 | 1.7552 / 27.51 | element 10 |
| 18 | -109.567 | d18 | air |  |
| 19 | 30.351 | 1.5 | 1.58313 / 59.38 | element 11, asphere |
| 20 | 39.738 | 1.29 | air |  |
| 21 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.146 | 4.02045E-05 | 2.51202E-07 | -1.6604E-09 | -9.07767E-13 |
| 8 | -0.729 | 2.3208E-05 | 3.54887E-07 | 0 | 0 |
| 9 | 0 | 4.51977E-05 | 3.40776E-07 | 0 | 0 |
| 15 | 0 | 2.11001E-05 | -1.23026E-06 | 0 | 0 |
| 19 | 0 | -1.27345E-04 | 1.79933E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.06 | mm | 0.0242 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.94 | mm | 0.0118 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.33 deg, position 1 | 4.63 | mm | 0.0926 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.94 | mm | 0.0118 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 11.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.94 | mm | 0.0118 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 16.7 | mm | 0.0668 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 2.94 | mm | 0.0118 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 23.5 | mm | 0.094 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 2.94 | mm | 0.0118 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 2.92646), `bf_2` (calculated 2.91778), `bf_3` (calculated
  2.91361), `bf_4` (calculated 2.90563), `bf_5` (calculated 2.8706): printed BF is the fixed spacing
  behind the last lens (the table adds up to it in air); the paraxial focus of the rounded table
  differs by a few hundredths.
