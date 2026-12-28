# Zoom lens, 9 elements, 5.12 to 49.23 mm, f/3.3 to 6

- lens: US7800833B2/example-5
- source: US7800833B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 49.23
- f_number: 3.3 to 6
- half_field_deg: 39.92 to 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Electronic imaging apparatus". It has 9
elements and 8 aspheric surfaces. The focal length is 5.12 to 49.23 mm at f/3.3 to 6, with a half
field of 39.92 to 4.5 degrees. The table gives 3 positions.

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
| 1 | 5.12 | 3.3 | 39.925 | 0.3 | 15.57 | 1.81 | 4.81 |
| 2 | 16.02 | 5.51 | 13.53 | 8.76 | 8.95 | 13.63 | 2.89 |
| 3 | 49.23 | 6 | 4.5 | 18.86 | 1.47 | 15.82 | 3.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.303 | 0.6 | 1.94595 / 17.98 | element 1 |
| 2 | 20.214 | 3.77 | 1.59201 / 67.02 | element 2 |
| 3 | -81.89 | d3 | air | asphere |
| 4 | -126.121 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 7.298 | 2.55 | air | asphere |
| 6 | -47.821 | 1.82 | 1.94595 / 17.98 | element 4 |
| 7 | -12.243 | 0.7 | 1.77377 / 47.17 | element 5 |
| 8 | 1048.205 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 4.74 | 2.61 | 1.59201 / 67.02 | element 6, asphere |
| 11 | -24.526 | 0.1 | air | asphere |
| 12 | 8.362 | 1.56 | 1.497 / 81.54 | element 7 |
| 13 | -11.267 | 0.42 | 1.62004 / 36.26 | element 8 |
| 14 | 3.425 | d14 | air |  |
| 15 | 23.304 | 2.94 | 1.58913 / 61.14 | element 9, asphere |
| 16 | -14.592 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 9.98895E-06 | -1.42502E-08 | 1.40262E-10 | -7.7986E-13 |
| 4 | 0 | 1.42993E-05 | -3.36962E-06 | 6.97681E-08 | -5.69362E-10 |
| 5 | 0.028 | 2.04098E-04 | -1.50503E-06 | 1.91466E-07 | -1.44606E-08 |
| 8 | 0.104 | -3.08161E-04 | -3.71109E-06 | 1.80523E-07 | 0 |
| 10 | 0 | -4.81405E-04 | 6.75956E-06 | -4.2443E-07 | 3.05963E-07 |
| 11 | 0 | 1.00467E-03 | 4.70567E-05 | -1.92213E-06 | 8.59706E-07 |
| 15 | 0.163 | 1.85121E-05 | 4.98422E-06 | -8.22837E-07 | 1.70212E-08 |
| 16 | 0.027 | 3.00013E-05 | 1.96174E-06 | -7.90283E-07 | 1.7106E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.32 | mm | 0.0253 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.925 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 16.02 | mm | 0.0641 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 49.23 | mm | 0.197 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.79 | mm | 0.0246 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
