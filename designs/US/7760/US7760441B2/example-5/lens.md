# Zoom lens, 8 elements, 6.45 to 31 mm, f/3.79 to 6

- lens: US7760441B2/example-5
- source: US7760441B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.45 to 31
- f_number: 3.79 to 6
- half_field_deg: 32.39 to 7.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.45 to 31 mm at f/3.79 to
6, with a half field of 32.39 to 7.04 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.45 | 3.79 | 32.39 | 0.41 | 8.66 | 2.9 | 4.23 |
| 2 | 9.27 | 4.79 | 23.54 | 0.86 | 6.64 | 7.85 | 3.34 |
| 3 | 13.88 | 5.17 | 15.57 | 4.31 | 4.22 | 8.55 | 4.88 |
| 4 | 20.72 | 5.58 | 10.36 | 8.42 | 3.41 | 11.03 | 3.35 |
| 5 | 31 | 6 | 7.04 | 10.94 | 1.4 | 12.71 | 3.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.211 | 0.7 | 1.84666 / 23.78 | element 1 |
| 2 | 13.442 | 3.13 | 1.58313 / 59.38 | element 2 |
| 3 | -46.093 | d3 | air | asphere |
| 4 | -15.712 | 0.7 | 1.52542 / 55.78 | element 3, asphere |
| 5 | 8.621 | 2.28 | air | asphere |
| 6 | -7.277 | 0.54 | 1.67003 / 47.23 | element 4 |
| 7 | 33.92 | 1.23 | 1.92286 / 18.9 | element 5 |
| 8 | -29.978 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 5.354 | 2.5 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -9.544 | 0.5 | air | asphere |
| 12 | 6.757 | 1.33 | 1.92286 / 18.9 | element 7 |
| 13 | 3.468 | d13 | air |  |
| 14 | 20.341 | 2.45 | 1.52542 / 55.78 | element 8, asphere |
| 15 | -16.411 | d15 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -8.699 | 1.05001E-05 | 2.42963E-07 | -7.69542E-09 | 7.49949E-11 |
| 4 | -69.107 | 5.61318E-04 | -5.30874E-06 | -2.51447E-11 | 5.53612E-10 |
| 5 | 0.582 | 2.12517E-03 | -9.16715E-05 | 6.17676E-06 | -1.0811E-07 |
| 10 | -3.923 | 1.44736E-03 | -1.82223E-04 | 7.71523E-07 | 9.49597E-10 |
| 11 | 7.044 | 8.61437E-04 | -3.74264E-05 | 4.81879E-07 | 4.53288E-10 |
| 14 | -72.49 | 1.08141E-03 | -3.8714E-05 | 1.17932E-06 | -1.71402E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.39 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.97 | mm | 0.0239 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.27 | mm | 0.0371 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.54 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.04 | mm | 0.0202 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 13.88 | mm | 0.0555 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.57 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.58 | mm | 0.0263 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 20.72 | mm | 0.0829 | printed | TABLE-US-00005 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 10.36 deg, position 4 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.07 | mm | 0.0203 | printed | TABLE-US-00005 or the text next to it |
| f_5 | focal length | position 5 | 31 | mm | 0.124 | printed | TABLE-US-00005 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 7.04 deg, position 5 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 5.06 | mm | 0.0202 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
