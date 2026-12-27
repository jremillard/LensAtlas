# Zoom lens, 10 elements, 6.06 to 23.5 mm, f/1.85 to 3.64

- lens: US8411378B2/example-5
- source: US8411378B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.06 to 23.5
- f_number: 1.85 to 3.64
- half_field_deg: 39.34 to 10.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 10 elements and 5 aspheric surfaces. The focal length is 6.06 to 23.5 mm at
f/1.85 to 3.64, with a half field of 39.34 to 10.99 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 6.06 | 1.85 | 39.345 | 30.79 | 4.96 | 3.92 |
| 2 | 8.49 | 2.03 | 29.27 | 18.2 | 6.91 | 4.79 |
| 3 | 11.9 | 2.32 | 21.445 | 9.73 | 10.69 | 5.57 |
| 4 | 16.69 | 2.69 | 15.565 | 3.26 | 16.07 | 7.17 |
| 5 | 23.5 | 3.64 | 10.99 | 2.01 | 28.97 | 3.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.308 | 1.3 | 1.58313 / 59.38 | element 1 |
| 2 | 12.456 | 4.68 | air | asphere |
| 3 | -73.175 | 1.2 | 1.816 / 46.62 | element 2 |
| 4 | 12.817 | 2.87 | air |  |
| 5 | 19.872 | 2.63 | 2.00069 / 25.46 | element 3 |
| 6 | 70.108 | d6 | air |  |
| 7 | infinity | 0.34 | air | stop |
| 8 | 15.669 | 1.99 | 1.7432 / 49.34 | element 4, asphere |
| 9 | 336.46 | 0.1 | air | asphere |
| 10 | 8.306 | 2.54 | 1.734 / 51.47 | element 5 |
| 11 | 16.309 | 0.8 | 1.76182 / 26.52 | element 6 |
| 12 | 6.314 | 2.02 | air |  |
| 13 | -100 | 0.7 | 1.69895 / 30.13 | element 7 |
| 14 | 19.39 | 2.5 | 1.51633 / 64.14 | element 8 |
| 15 | -14.108 | d15 | air | asphere |
| 16 | 18.851 | 2.7 | 1.48749 / 70.23 | element 9 |
| 17 | -36.406 | d17 | air |  |
| 18 | -38.875 | 1 | 1.58313 / 59.38 | element 10, asphere |
| 19 | infinity | 1 | air |  |
| 20 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.898 | 4.94412E-05 | 5.12783E-08 | -3.52831E-09 | -2.6388E-12 |
| 8 | -0.869 | 1.24216E-05 | 1.18371E-06 | 0 | 0 |
| 9 | 0 | 4.55665E-05 | 1.32355E-06 | 0 | 0 |
| 15 | 0 | 2.41865E-05 | -8.36542E-07 | 0 | 0 |
| 18 | 0 | -1.81199E-04 | 2.47633E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.06 | mm | 0.0242 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.65 | mm | 0.0106 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.345 deg, position 1 | 4.63 | mm | 0.0926 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 8.49 | mm | 0.034 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.65 | mm | 0.0106 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 11.9 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.65 | mm | 0.0106 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 16.69 | mm | 0.0668 | printed | TABLE-US-00005 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 2.65 | mm | 0.0106 | printed | TABLE-US-00005 or the text next to it |
| f_5 | focal length | position 5 | 23.5 | mm | 0.094 | printed | TABLE-US-00005 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 2.65 | mm | 0.0118 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 3.28076), `bf_2` (calculated 3.28646), `bf_3` (calculated 3.28841), `bf_4` (calculated
  3.2842), `bf_5` (calculated 3.28056). The patent means something else, or the number was misread.
