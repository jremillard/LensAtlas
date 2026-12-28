# Zoom lens, 9 elements, 2.12 to 11.35 mm, f/1.42 to 2.57

- lens: US10908400B2/example-4
- source: US10908400B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.12 to 11.35
- f_number: 1.42 to 2.57
- half_field_deg: 42.5 to 7.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, image pickup apparatus including
the same, and control device for the same". It has 9 elements and 2 aspheric surfaces. The focal
length is 2.12 to 11.35 mm at f/1.42 to 2.57, with a half field of 42.5 to 7.9 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.12 | 1.42 | 42.5 | 1.81 | 9.87 | 8.75 | 1.58 |
| 2 | 7.26 | 1.99 | 12.2 | 11.11 | 0.57 | 5.08 | 5.25 |
| 3 | 11.35 | 2.57 | 7.9 | 10.67 | 1.01 | 1.4 | 8.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.819 | 3.08 | 1.7725 / 49.6 | element 1 |
| 2 | -202.547 | 0.7 | 1.95906 / 17.5 | element 2 |
| 3 | 898.16 | d3 | air |  |
| 4 | -432.245 | 0.4 | 1.91082 / 35.3 | element 3 |
| 5 | 4.608 | 2.11 | air |  |
| 6 | -11.549 | 0.35 | 1.76493 / 50.2 | element 4 |
| 7 | 34.272 | 0.33 | air |  |
| 8 | 13.264 | 1.02 | 1.95906 / 17.5 | element 5 |
| 9 | -322.579 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 4.929 | 2.8 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -12.322 | 0.15 | air | asphere |
| 13 | 5.964 | 2.16 | 1.51145 / 55.9 | element 7 |
| 14 | -22.561 | 0.35 | 2.00087 / 26.8 | element 8 |
| 15 | 3.769 | 1.05 | air |  |
| 16 | 6.6 | 1.7 | 1.68035 / 41.9 | element 9 |
| 17 | -12.764 | d17 | air |  |
| 18 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -9.52184E-04 | -2.14554E-05 | 9.1037E-07 | -1.04537E-07 | 1.13956E-09 |
| 12 | 0 | 6.01782E-04 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.12 | mm | 0.00848 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.11 | mm | 0.0164 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.5 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 7.26 | mm | 0.029 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.78 | mm | 0.0311 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 11.35 | mm | 0.0454 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.45 | mm | 0.0458 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
