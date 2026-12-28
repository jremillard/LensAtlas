# Zoom lens, 13 elements, 5 to 208 mm, f/3.5 to 7.07

- lens: US9069156B2/example-1
- source: US9069156B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 208
- f_number: 3.5 to 7.07
- half_field_deg: 33.68 to 1.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 5 to 208 mm at f/3.5 to
7.07, with a half field of 33.68 to 1.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 3.5 | 33.68 | 0.78 | 33.93 | 11.32 | 3.6 | 5.56 | 10.89 |
| 2 | 12.64 | 5 | 17.05 | 13.96 | 16.43 | 4.43 | 4.14 | 5.69 | 18.82 |
| 3 | 208 | 7.07 | 1.07 | 59.59 | 1.4 | 0 | 8.33 | 27.38 | 10.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.764 | 1.8 | 1.91082 / 35.3 | element 1 |
| 2 | 49.636 | 4.38 | 1.497 / 81.5 | element 2 |
| 3 | -171.988 | 0.18 | air |  |
| 4 | 40.807 | 3.01 | 1.497 / 81.5 | element 3 |
| 5 | 126.402 | d5 | air |  |
| 6 | 157.21 | 0.95 | 1.883 / 40.8 | element 4 |
| 7 | 8.768 | 4.76 | air |  |
| 8 | -35.634 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 30.47 | 0.2 | air |  |
| 10 | 17.427 | 1.78 | 1.95906 / 17.5 | element 6 |
| 11 | 65.831 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.728 | 2.99 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -2789.552 | 1.65 | air | asphere |
| 15 | 24.031 | 0.6 | 1.7725 / 49.62 | element 8 |
| 16 | 11.205 | 0.36 | air |  |
| 17 | 15.956 | 0.6 | 2.001 / 29.1 | element 9 |
| 18 | 11.273 | 2.37 | 1.497 / 81.5 | element 10 |
| 19 | -28.103 | d19 | air |  |
| 20 | 31.461 | 0.7 | 1.70154 / 41.2 | element 11 |
| 21 | 16.418 | d21 | air |  |
| 22 | 23.373 | 2.76 | 1.801 / 35 | element 12 |
| 23 | -20.628 | 0.6 | 1.84666 / 23.8 | element 13 |
| 24 | 402.226 | d24 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.861394 | 6.4351E-06 | 4.28494E-07 | -7.79572E-09 | 2.62605E-10 |
| 14 | -3115240 | 4.30164E-06 | 5.58889E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.72 | mm | 0.0469 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.64 | mm | 0.0506 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.65 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 208 | mm | 0.832 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.73 | mm | 0.104 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
