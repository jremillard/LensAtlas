# Zoom lens, 10 elements, 5.13 to 49 mm, f/3.36 to 6.08

- lens: US8873169B2/embodiment-1
- source: US8873169B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 49
- f_number: 3.36 to 6.08
- half_field_deg: 37.53 to 4.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus using
the same". It has 10 elements and 5 aspheric surfaces. The focal length is 5.13 to 49 mm at f/3.36
to 6.08, with a half field of 37.53 to 4.43 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d14 | d16 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.36 | 37.53 | 1.22 | 14.18 | 1 | 1 | 5.77 |
| 2 | 17.23 | 4.65 | 12.89 | 11.95 | 3.23 | 2.55 | 3.84 | 9.11 |
| 3 | 49 | 6.08 | 4.43 | 22.28 | 0.74 | 3.31 | 14.85 | 3.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.65 | 0.8 | 1.95906 / 17.5 | element 1 |
| 2 | 17.488 | 3.5 | 1.55332 / 71.7 | element 2 |
| 3 | -359.338 | d3 | air | asphere |
| 4 | -25.796 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 5.023 | 2.5 | air | asphere |
| 6 | 10.101 | 1.2 | 1.95906 / 17.5 | element 4 |
| 7 | 20.039 | d7 | air |  |
| 8 | 7.048 | 1.2 | 1.58313 / 59.4 | element 5, asphere |
| 9 | -41.006 | 0.92 | air | asphere |
| 10 | infinity | 1.48 | air | stop |
| 11 | 11.557 | 0.5 | 1.92286 / 18.9 | element 6 |
| 12 | 6.44 | 0.4 | air |  |
| 13 | 56.317 | 1.4 | 1.60311 / 60.6 | element 7 |
| 14 | -10.373 | d14 | air |  |
| 15 | -34.865 | 0.5 | 1.48749 / 70.2 | element 8 |
| 16 | 17.99 | d16 | air |  |
| 17 | 11.617 | 2.1 | 1.7725 / 49.6 | element 9 |
| 18 | -64.509 | 0.6 | 1.95906 / 17.5 | element 10 |
| 19 | 81.531 | d19 | air |  |
| 20 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 21 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -5252.01 | -5.32692E-06 | 1.3816E-07 | -1.21432E-09 | 4.58382E-12 |
| 4 | -5.93737 | -1.05872E-04 | 1.35712E-05 | -4.27092E-07 | 5.42567E-09 |
| 5 | -0.784622 | -1.58812E-04 | 3.33811E-05 | -1.64768E-06 | 4.75099E-08 |
| 8 | -1.80199 | 1.63638E-04 | 5.62224E-05 | -1.34525E-06 | -4.81908E-07 |
| 9 | -184.161 | -2.39636E-04 | 7.88378E-05 | -1.54282E-06 | -6.56528E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.19 | mm | 0.0288 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.53 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.23 | mm | 0.0689 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.54 | mm | 0.0422 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.09 | mm | 0.0245 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
