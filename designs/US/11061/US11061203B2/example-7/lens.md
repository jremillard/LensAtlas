# Zoom lens, 11 elements, 12.06 to 48.26 mm, f/1.75 to 4.2

- lens: US11061203B2/example-7
- source: US11061203B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.06 to 48.26
- f_number: 1.75 to 4.2
- half_field_deg: 41.7 to 12.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus and
image pickup system including the zoom lens". It has 11 elements and 2 aspheric surfaces. The focal
length is 12.06 to 48.26 mm at f/1.75 to 4.2, with a half field of 41.7 to 12.56 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 12.06 | 1.75 | 41.7 | 49.34 | 0.92 | 1.58 | 11.44 |
| 2 | 23.8 | 2.8 | 24.31 | 27.44 | 5.94 | 28.29 | 1.61 |
| 3 | 48.26 | 4.2 | 12.56 | 5.54 | 14.83 | 41.91 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 191.892 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 21.122 | 11.88 | air |  |
| 3 | -48.942 | 1.5 | 1.48749 / 70.2 | element 2 |
| 4 | 176.773 | 2 | air |  |
| 5 | 63.664 | 2.68 | 1.89286 / 20.4 | element 3 |
| 6 | 243.745 | d6 | air |  |
| 7 | infinity | 2.11 | air | stop |
| 8 | 45.281 | 5.16 | 1.58313 / 59.4 | element 4, asphere |
| 9 | -72.2 | 3 | air | asphere |
| 10 | 22.298 | 6.06 | 1.497 / 81.5 | element 5 |
| 11 | -65.669 | 2.28 | air |  |
| 12 | 68.647 | 0.9 | 1.90366 / 31.3 | element 6 |
| 13 | 17.579 | 2.45 | air |  |
| 14 | 39.276 | 3.3 | 1.497 / 81.5 | element 7 |
| 15 | -36.706 | d15 | air |  |
| 16 | -50.271 | 0.8 | 1.497 / 81.5 | element 8 |
| 17 | 27.179 | d17 | air |  |
| 18 | 27.447 | 6.09 | 1.83481 / 42.7 | element 9 |
| 19 | -75.046 | 1.2 | 1.68893 / 31.1 | element 10 |
| 20 | 21.558 | 2.04 | air |  |
| 21 | 34.199 | 4.14 | 1.497 / 81.5 | element 11 |
| 22 | -85.407 | d22 | air |  |
| 23 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 24 | infinity | 4.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.30185E-05 | 3.9668E-08 | -2.2532E-10 | 6.55663E-13 | 5.58643E-15 |
| 9 | 0 | 2.67549E-06 | 2.76907E-08 | 1.16606E-10 | -1.77003E-12 | 1.27104E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.06 | mm | 0.0482 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 16.58 | mm | 0.0663 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.7 deg, position 1 | 10.75 | mm | 0.215 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 23.8 | mm | 0.0952 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.75 | mm | 0.027 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.31 deg, position 2 | 10.75 | mm | 0.215 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 48.26 | mm | 0.193 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.14 | mm | 0.0246 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.56 deg, position 3 | 10.75 | mm | 0.215 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 8.4054), `ih_2` (calculated 9.99379), `ih_3` (calculated
  10.5326): the printed height is that without distortion.
