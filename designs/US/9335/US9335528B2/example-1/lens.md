# Zoom lens, 13 elements, 4.63 to 131.62 mm, f/3.29 to 7.1

- lens: US9335528B2/example-1
- source: US9335528B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.63 to 131.62
- f_number: 3.29 to 7.1
- half_field_deg: 35.73 to 1.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 4 aspheric surfaces. The focal length is 4.63 to 131.62
mm at f/3.29 to 7.1, with a half field of 35.73 to 1.69 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 3.29 | 35.73 | 0.57 | 26.4 | 1.75 | 2.47 | 7.16 |
| 2 | 7.35 | 3.74 | 26.84 | 4.12 | 18 | 1.7 | 2.83 | 10.17 |
| 3 | 16.24 | 4.66 | 13.42 | 12.01 | 9.66 | 2.08 | 3.12 | 15.95 |
| 4 | 70.86 | 5.71 | 3.13 | 26.53 | 1.94 | 7.16 | 9.72 | 13.1 |
| 5 | 131.62 | 7.1 | 1.69 | 29.17 | 0.9 | 6.52 | 19.37 | 3.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.488 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 27.413 | 3.48 | 1.497 / 81.5 | element 2 |
| 3 | -1396.007 | 0.05 | air |  |
| 4 | 27.911 | 2.09 | 1.60311 / 60.6 | element 3 |
| 5 | 86.272 | d5 | air |  |
| 6 | 154.261 | 0.45 | 1.83481 / 42.7 | element 4 |
| 7 | 6.269 | 3.65 | air |  |
| 8 | -21.815 | 0.35 | 1.83481 / 42.7 | element 5 |
| 9 | 21.815 | 0.05 | air |  |
| 10 | 13.237 | 1.7 | 1.95906 / 17.5 | element 6 |
| 11 | 106.482 | d11 | air |  |
| 12 | infinity | -0.5 | air |  |
| 13 | 7.234 | 2.1 | 1.4971 / 81.6 | element 7, asphere |
| 14 | -199.138 | 1.34 | air | asphere |
| 15 | infinity | 0.76 | air | stop |
| 16 | 8.18 | 0.4 | 1.84666 / 23.9 | element 8 |
| 17 | 5.343 | 0.42 | air |  |
| 18 | 7.846 | 2.2 | 1.4971 / 81.6 | element 9, asphere |
| 19 | -47.001 | 0 | air | asphere |
| 20 | infinity | d20 | air |  |
| 21 | -26.975 | 0.4 | 1.7725 / 49.6 | element 10 |
| 22 | 6.416 | 1.35 | 1.69895 / 30.1 | element 11 |
| 23 | 25.915 | d23 | air |  |
| 24 | 20.007 | 2.9 | 1.83481 / 42.7 | element 12 |
| 25 | -14.903 | 0.4 | 1.92286 / 18.9 | element 13 |
| 26 | -41.483 | d26 | air |  |
| 27 | infinity | 1 | 1.51633 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.288215 | 1.28893E-06 | -6.29316E-06 | -5.63728E-07 |
| 14 | 1961.07 | 3.61806E-04 | -2.68335E-05 | 0 |
| 18 | -1.14104 | 1.02915E-03 | -4.2235E-05 | -2.1843E-08 |
| 19 | 0 | 5.50949E-04 | -3.75122E-05 | -3.14285E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.82 | mm | 0.0353 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.73 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 7.35 | mm | 0.0294 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.83 | mm | 0.0473 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.84 deg, position 2 | 3.72 | mm | 0.0744 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 16.24 | mm | 0.065 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 17.61 | mm | 0.0704 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.42 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 70.86 | mm | 0.283 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 14.76 | mm | 0.059 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 3.13 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 131.62 | mm | 0.526 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 5.31 | mm | 0.0658 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 1.69 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.93512), `ih_2` (calculated 3.55456): the printed height
  is that without distortion.
