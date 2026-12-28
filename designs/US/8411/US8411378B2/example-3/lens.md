# Zoom lens, 10 elements, 6.06 to 23.5 mm, f/1.85 to 3.74

- lens: US8411378B2/example-3
- source: US8411378B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.06 to 23.5
- f_number: 1.85 to 3.74
- half_field_deg: 39.64 to 10.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 10 elements and 6 aspheric surfaces. The focal length is 6.06 to 23.5 mm at
f/1.85 to 3.74, with a half field of 39.64 to 10.99 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d16 |
|---|---|---|---|---|---|---|
| 1 | 6.06 | 1.85 | 39.64 | 32.34 | 5.92 | 3.51 |
| 2 | 8.51 | 2.06 | 29.575 | 19.38 | 8.24 | 4.46 |
| 3 | 11.9 | 2.39 | 21.58 | 11.01 | 12.98 | 5.01 |
| 4 | 16.7 | 2.77 | 15.55 | 3.77 | 18.23 | 7.46 |
| 5 | 23.5 | 3.74 | 10.995 | 2.35 | 32.78 | 3.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -282.325 | 1.2 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 10.755 | 5.86 | air | asphere |
| 3 | 22.023 | 1.97 | 1.94595 / 17.98 | element 2 |
| 4 | 43.142 | d4 | air |  |
| 5 | infinity | 0.34 | air | stop |
| 6 | 25.472 | 1.94 | 1.7432 / 49.34 | element 3, asphere |
| 7 | -61.633 | 0.1 | air | asphere |
| 8 | 8.004 | 2.6 | 1.816 / 46.62 | element 4 |
| 9 | 13.838 | 0.72 | 1.76182 / 26.52 | element 5 |
| 10 | 6.145 | 2.1 | air |  |
| 11 | -100 | 0.7 | 1.69895 / 30.13 | element 6 |
| 12 | 13.741 | 2.5 | 1.51633 / 64.14 | element 7 |
| 13 | -17.837 | d13 | air | asphere |
| 14 | 28.33 | 2.9 | 1.72916 / 54.68 | element 8 |
| 15 | -18.314 | 0.7 | 1.7552 / 27.51 | element 9 |
| 16 | -77.317 | d16 | air |  |
| 17 | 25.78 | 1.5 | 1.58313 / 59.38 | element 10, asphere |
| 18 | 69.992 | 1 | air |  |
| 19 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.67 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.30751E-05 | -4.90264E-07 | 2.49616E-09 | -5.98519E-12 |
| 2 | -0.866 | 6.88861E-05 | -1.04386E-07 | 0 | 0 |
| 6 | -3.859 | -2.73265E-05 | -1.72763E-06 | 0 | 0 |
| 7 | 0 | -2.68318E-05 | -1.58231E-06 | 0 | 0 |
| 13 | 0 | 3.5192E-05 | 6.27719E-07 | 0 | 0 |
| 17 | 0 | -6.43919E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.06 | mm | 0.0242 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.82 | mm | 0.0113 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.64 deg, position 1 | 4.63 | mm | 0.0926 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 8.51 | mm | 0.034 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.82 | mm | 0.0113 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 11.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.82 | mm | 0.0113 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 16.7 | mm | 0.0668 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 2.82 | mm | 0.0113 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 23.5 | mm | 0.094 | printed | TABLE-US-00003 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 2.82 | mm | 0.0118 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_5` (calculated 2.80221): printed BF is the fixed spacing behind the last
  lens (the table adds up to it in air); the paraxial focus of the rounded table differs by a few
  hundredths.
