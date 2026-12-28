# Zoom lens, 7 elements, 6.8 to 19.6 mm, f/3.02 to 6

- lens: US7646547B2/example-6
- source: US7646547B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.8 to 19.6
- f_number: 3.02 to 6
- half_field_deg: 32.51 to 11.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens and image pickup
apparatus equipped with same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.8 to
19.6 mm at f/3.02 to 6, with a half field of 32.51 to 11.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 6.8 | 3.02 | 32.51 | 10.74 | 3.12 | 2.54 |
| 2 | 13.73 | 4.68 | 15.46 | 3.88 | 10.34 | 1.76 |
| 3 | 19.6 | 6 | 11.04 | 1.59 | 15.3 | 1.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.953 | 0.5 | 1.497 / 81.54 | element 1, asphere |
| 2 | 15.249 | 1.15 | 1.84666 / 23.78 | element 2 |
| 3 | 26.475 | d3 | air | asphere |
| 4 | infinity | -0.04 | air | stop |
| 5 | 8.978 | 1.6 | 1.72916 / 54.68 | element 3, asphere |
| 6 | -20 | 1.2 | 1.497 / 81.54 | element 4 |
| 7 | 74.759 | 0.1 | air | asphere |
| 8 | 7.513 | 1.75 | 1.83481 / 42.71 | element 5 |
| 9 | -9.872 | 1.74 | 1.76182 / 26.52 | element 6 |
| 10 | 4.335 | d10 | air |  |
| 11 | 25 | 1.9 | 1.8061 / 40.92 | element 7 |
| 12 | -12.236 | d12 | air | asphere |
| 13 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.54348E-04 | -8.86833E-06 | 2.2167E-07 | -2.53096E-09 |
| 3 | 0 | 1.83539E-04 | 0 | 0 | 0 |
| 5 | 0 | -1.39402E-04 | 6.2947E-05 | -1.20011E-05 | 9.09887E-07 |
| 7 | 0 | 5.75303E-04 | 6.03497E-05 | -1.13984E-05 | 9.36213E-07 |
| 12 | 0 | 5.72875E-04 | -2.78681E-05 | 8.4903E-07 | -1.01158E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.05 | mm | 0.0162 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.51 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 13.73 | mm | 0.0549 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.26 | mm | 0.013 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 19.6 | mm | 0.0784 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.91 | mm | 0.0116 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
