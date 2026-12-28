# Zoom lens, 16 elements, 28.8 to 67.9 mm, f/2.88

- lens: US12669687B2/example-4
- source: US12669687B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 67.9
- f_number: 2.88
- half_field_deg: 34.93 to 17.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 16 elements and 4 aspheric surfaces. The focal length is 28.8 to 67.9 mm at f/2.88,
with a half field of 34.93 to 17.67 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d16 | d19 | d23 | d25 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.88 | 34.93 | 0.93 | 21.92 | 4.14 | 2 | 3.31 | 12.42 | 1 | 13 |
| 2 | 49 | 2.88 | 23.82 | 17.37 | 7.63 | 2.68 | 3.46 | 3.13 | 12.6 | 1 | 24.49 |
| 3 | 67.9 | 2.88 | 17.67 | 29.29 | 3.07 | 2.05 | 4.09 | 2 | 13.73 | 4.55 | 30.79 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.594 | 7.59 | 1.497 / 81.7 | element 1 |
| 2 | -835.318 | d2 | air |  |
| 3 | 73.28 | 1.6 | 1.8919 / 37.1 | element 2 |
| 4 | 21.548 | 7.37 | air |  |
| 5 | -369.959 | 1.25 | 1.60311 / 60.6 | element 3 |
| 6 | 21.168 | 6.95 | 1.90366 / 31.3 | element 4 |
| 7 | 289.158 | 4.06 | air |  |
| 8 | -36.165 | 1 | 1.8515 / 40.8 | element 5 |
| 9 | -91.177 | d9 | air |  |
| 10 | infinity | 0.6 | air | stop |
| 11 | 44.013 | 3.47 | 2.001 / 29.1 | element 6 |
| 12 | -750 | 2.36 | air |  |
| 13 | 107.718 | 3.73 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -69.983 | 2.47 | air | asphere |
| 15 | -39.067 | 1.2 | 1.77047 / 29.7 | element 8 |
| 16 | 199.294 | d16 | air |  |
| 17 | infinity | 1.2 | 1.85478 / 24.8 | element 9 |
| 18 | 29.445 | 6.2 | 1.497 / 81.7 | element 10 |
| 19 | -54.091 | d19 | air |  |
| 20 | 54.923 | 4.13 | 1.58313 / 59.4 | element 11, asphere |
| 21 | -150.167 | 0.2 | air | asphere |
| 22 | 75.662 | 6.75 | 1.59522 / 67.7 | element 12 |
| 23 | -33.194 | d23 | air |  |
| 24 | 83.342 | 1.1 | 1.6134 / 44.3 | element 13 |
| 25 | 24.485 | d25 | air |  |
| 26 | -41.988 | 1.3 | 1.744 / 44.8 | element 14 |
| 27 | 59.444 | 3.71 | 1.92286 / 20.9 | element 15 |
| 28 | -750 | d28 | air |  |
| 29 | 150 | 3 | 2.001 / 29.1 | element 16 |
| 30 | -1033.371 | d30 | air |  |
| 31 | infinity | 2 | 1.544 / 66.3 |  |
| 32 | infinity | 1.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -4.20525E-06 | -3.82772E-08 | 2.7721E-10 | -1.84598E-12 | 4.133E-15 |
| 14 | 0 | -7.76915E-07 | -4.58293E-08 | 3.25378E-10 | -1.82949E-12 | 3.89584E-15 |
| 20 | 0 | -4.04521E-06 | -3.55365E-08 | 3.62232E-11 | -4.52586E-13 | -5.35347E-16 |
| 21 | 0 | 9.66538E-06 | -2.63857E-08 | 2.80285E-11 | -5.56106E-13 | 1.71401E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.39 | mm | 0.0616 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.93 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 49 | mm | 0.196 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 26.87 | mm | 0.107 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 33.17 | mm | 0.133 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 18.7609): printed image height 21.64 is the nominal
  (distortion-corrected) sensor half diagonal; the printed half angle gives about 18.8 mm real
  chief-ray height at wide.
