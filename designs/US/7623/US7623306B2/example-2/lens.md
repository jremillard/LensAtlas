# Zoom lens, 9 elements, 5.12 to 49.14 mm, f/3.3 to 6

- lens: US7623306B2/example-2
- source: US7623306B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.12 to 49.14
- f_number: 3.3 to 6
- half_field_deg: 39.92 to 4.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.12 to 49.14 mm at f/3.3
to 6, with a half field of 39.92 to 4.54 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 3.3 | 39.92 | 0.3 | 15.57 | 1.72 | 4.89 |
| 2 | 8.9 | 4.46 | 23.865 | 3.4 | 11.92 | 8.54 | 3.73 |
| 3 | 15.88 | 5.52 | 13.65 | 8.75 | 8.99 | 13.49 | 3.06 |
| 4 | 27.7 | 6.23 | 8.04 | 13.81 | 5.99 | 16.59 | 3.11 |
| 5 | 49.14 | 6 | 4.54 | 18.86 | 1.48 | 15.72 | 3.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.303 | 0.6 | 1.94595 / 17.98 | element 1 |
| 2 | 20.237 | 3.76 | 1.59201 / 67.02 | element 2 |
| 3 | -82.436 | d3 | air | asphere |
| 4 | -219.74 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 7.141 | 2.53 | air | asphere |
| 6 | -47.821 | 1.82 | 1.94595 / 17.98 | element 4 |
| 7 | -12.245 | 0.7 | 1.77377 / 47.17 | element 5 |
| 8 | 919.839 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 4.768 | 2.63 | 1.59201 / 67.02 | element 6, asphere |
| 11 | -24.563 | 0.1 | air | asphere |
| 12 | 8.337 | 1.59 | 1.497 / 81.54 | element 7 |
| 13 | -10.981 | 0.42 | 1.62004 / 36.26 | element 8 |
| 14 | 3.43 | d14 | air |  |
| 15 | 21.48 | 2.76 | 1.58313 / 59.38 | element 9, asphere |
| 16 | -15.083 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 9.88614E-06 | -1.28397E-08 | 1.38079E-10 | -8.10609E-13 |
| 4 | 0 | -1.03099E-04 | -1.36657E-07 | 2.9264E-08 | -3.65204E-10 |
| 5 | 0.023 | 7.2611E-05 | -2.75668E-06 | 3.09987E-07 | -1.63736E-08 |
| 8 | 0.063 | -3.13E-04 | -2.92989E-06 | 1.78401E-07 | 0 |
| 10 | 0 | -4.61273E-04 | 5.42473E-06 | -4.5329E-07 | 2.94654E-07 |
| 11 | 0 | 1.00343E-03 | 4.2836E-05 | -1.89374E-06 | 8.23287E-07 |
| 15 | 0.149 | 2.11614E-05 | 2.04085E-06 | -5.91451E-07 | 1.16248E-08 |
| 16 | 0.029 | 5.23199E-05 | -5.01045E-06 | -3.86855E-07 | 9.37526E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.92 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 8.9 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.865 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.18 | mm | 0.0207 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 15.88 | mm | 0.0635 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.65 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.48 | mm | 0.0179 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 27.7 | mm | 0.111 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 8.04 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.53 | mm | 0.0181 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 49.14 | mm | 0.197 | printed | TABLE-US-00002 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.54 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.94 | mm | 0.0246 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful values** `bf_2` (calculated 5.15744), `bf_3` (calculated 4.44525), `bf_4` (calculated
  4.483), `bf_5` (calculated 4.90459): two-decimal spacings of the zoom data; BF printed agrees with
  the table spaces (plates t/n), the paraxial value differs slightly.
- **Doubtful value** `f_4` (calculated 27.5841): the telephoto-side focal length of the rounded
  spacings differs from the printed one by about 0.5% (total length adds up).
