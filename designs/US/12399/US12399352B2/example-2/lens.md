# Zoom lens, 13 elements, 18.5 to 54.02 mm, f/4.12 to 6.48

- lens: US12399352B2/example-2
- source: US12399352B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 54.02
- f_number: 4.12 to 6.48
- half_field_deg: 48.65 to 21.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image-capturing apparatus". It
has 13 elements and 2 aspheric surfaces. The focal length is 18.5 to 54.02 mm at f/4.12 to 6.48,
with a half field of 48.65 to 21.91 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d10 | d12 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 4.12 | 48.65 | 0.69 | 29.53 | 3.66 | 2.96 | 4.64 | 6.84 | 23.41 |
| 2 | 31.67 | 5.26 | 34.97 | 9.3 | 12.55 | 4.49 | 2.2 | 5.41 | 26.62 | 19.49 |
| 3 | 54.02 | 6.48 | 21.91 | 24.76 | 0.36 | 5.66 | 0.84 | 6.76 | 39.18 | 29.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.137 | 5.05 | 1.62041 / 60.3 | element 1 |
| 2 | 181.038 | d2 | air |  |
| 3 | 92.646 | 1.5 | 1.8707 / 40.7 | element 2 |
| 4 | 18.435 | 5.04 | air |  |
| 5 | 53.487 | 1.3 | 1.7725 / 49.6 | element 3 |
| 6 | 20.012 | 7.39 | air |  |
| 7 | -38.576 | 1.2 | 1.497 / 81.6 | element 4 |
| 8 | 66.841 | 0.25 | air |  |
| 9 | 38.597 | 5.51 | 1.91082 / 35.3 | element 5 |
| 10 | -90.457 | d10 | air |  |
| 11 | 135.23 | 2.47 | 1.59282 / 68.6 | element 6 |
| 12 | -104.831 | d12 | air |  |
| 13 | infinity | 1.17 | air | stop |
| 14 | 22.495 | 1 | 1.755 / 52.3 | element 7 |
| 15 | 14.326 | 4.05 | 1.55032 / 75.5 | element 8 |
| 16 | -136.741 | 0.97 | air |  |
| 17 | 37.075 | 3.53 | 1.59282 / 68.6 | element 9 |
| 18 | -17.869 | 1 | 1.883 / 40.8 | element 10 |
| 19 | -62.442 | d19 | air |  |
| 20 | 40.861 | 1.2 | 1.8707 / 40.7 | element 11 |
| 21 | 16.342 | d21 | air |  |
| 22 | -22.506 | 2.5 | 1.5311 / 55.9 | element 12, asphere |
| 23 | -17.759 | d23 | air | asphere |
| 24 | -74.828 | 4.73 | 1.497 / 81.6 | element 13 |
| 25 | -36.656 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | 5.20682E-05 | 5.88541E-07 | 4.66887E-09 | -5.97942E-11 |
| 23 | 0 | 4.72873E-05 | 3.63857E-07 | 4.3045E-09 | -3.23834E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 23.41 | mm | 0.0936 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.65 deg, position 1 | 18.5 | mm | 0.37 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 31.67 | mm | 0.127 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.49 | mm | 0.078 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 54.02 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 29.34 | mm | 0.117 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
