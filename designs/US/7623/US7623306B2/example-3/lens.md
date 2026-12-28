# Zoom lens, 9 elements, 5.06 to 48.7 mm, f/3.28 to 6

- lens: US7623306B2/example-3
- source: US7623306B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.06 to 48.7
- f_number: 3.28 to 6
- half_field_deg: 39.95 to 4.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.06 to 48.7 mm at f/3.28
to 6, with a half field of 39.95 to 4.53 degrees. The table gives 5 positions.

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
| 1 | 5.06 | 3.28 | 39.945 | 0.3 | 15.14 | 2.27 | 4.42 |
| 2 | 8.86 | 4.47 | 23.69 | 3.35 | 11.64 | 9.1 | 3.12 |
| 3 | 15.96 | 5.52 | 13.485 | 8.46 | 8.26 | 13.84 | 2.93 |
| 4 | 28.69 | 6.12 | 7.64 | 14.29 | 5.48 | 16.29 | 2.74 |
| 5 | 48.7 | 6 | 4.525 | 18.62 | 1.38 | 15.91 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.99 | 0.6 | 1.94595 / 17.98 | element 1 |
| 2 | 20.019 | 3.61 | 1.59201 / 67.02 | element 2 |
| 3 | -81.323 | d3 | air | asphere |
| 4 | -120.343 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 7.138 | 2.77 | air | asphere |
| 6 | -48.976 | 1.72 | 1.94595 / 17.98 | element 4 |
| 7 | -12.251 | 0.7 | 1.77377 / 47.17 | element 5 |
| 8 | 1310.386 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 4.648 | 2.44 | 1.59201 / 67.02 | element 6, asphere |
| 11 | -25.249 | 0.1 | air | asphere |
| 12 | 8.391 | 1.69 | 1.497 / 81.54 | element 7 |
| 13 | -9.075 | 0.41 | 1.62004 / 36.26 | element 8 |
| 14 | 3.396 | d14 | air |  |
| 15 | 19.261 | 2.73 | 1.58313 / 59.38 | element 9, asphere |
| 16 | -15.256 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.03825E-05 | -1.09686E-08 | 1.03239E-10 | -7.0548E-13 | 0 |
| 4 | 0 | 2.53758E-05 | -2.04119E-06 | -5.21683E-09 | 1.10039E-09 | -1.40661E-11 |
| 5 | 0 | 1.79565E-04 | 5.9284E-06 | -2.40236E-07 | 7.83407E-10 | -2.27842E-10 |
| 8 | 0 | -2.85375E-04 | -6.34205E-06 | 3.63832E-07 | -6.27532E-09 | 7.03393E-11 |
| 10 | 0 | -3.49019E-04 | 1.94245E-05 | 2.17727E-06 | -1.06653E-07 | 4.92651E-08 |
| 11 | 0 | 1.2994E-03 | 5.92894E-05 | 4.07093E-06 | -1.60185E-07 | 1.4604E-07 |
| 15 | 2.172 | 7.72343E-05 | -1.12668E-06 | -4.04629E-07 | 7.67814E-09 | 0 |
| 16 | -0.705 | 1.42731E-04 | -8.06584E-06 | -3.02058E-07 | 8.22055E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.945 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.92 | mm | 0.0237 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 8.86 | mm | 0.0354 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.69 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.56 | mm | 0.0182 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 15.96 | mm | 0.0638 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.485 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.35 | mm | 0.0174 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 28.69 | mm | 0.115 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.64 deg, position 4 | 3.83 | mm | 0.0766 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.15 | mm | 0.0166 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 48.7 | mm | 0.195 | printed | TABLE-US-00003 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.525 deg, position 5 | 3.83 | mm | 0.0766 | printed | TABLE-US-00003 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.49 | mm | 0.0244 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful values** `f_4` (calculated 28.5127), `f_5` (calculated 48.4676): the telephoto-side
  focal length of the rounded spacings differs from the printed one by about 0.5% (total length adds
  up).
