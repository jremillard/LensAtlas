# Zoom lens, 12 elements, 20.6 to 39 mm, f/4.1

- lens: US12625353B2/example-8
- source: US12625353B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 39
- f_number: 4.1
- half_field_deg: 46.54 to 29.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and apparatus including the same".
It has 12 elements and 4 aspheric surfaces. The focal length is 20.6 to 39 mm at f/4.1, with a half
field of 46.54 to 29.03 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 20.6 | 4.1 | 46.54 | 18.34 | 1.5 | 2.88 |
| 2 | 28.46 | 4.1 | 37.19 | 9.92 | 0.59 | 12.21 |
| 3 | 39 | 4.1 | 29.03 | 1.5 | 1.68 | 19.54 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.207 | 1.5 | 1.56873 / 63.1 | element 1 |
| 2 | 16.622 | 7.57 | air |  |
| 3 | -68.318 | 1.05 | 1.59282 / 68.6 | element 2 |
| 4 | 20.188 | 1.88 | air |  |
| 5 | 22.177 | 4.81 | 1.673 / 38.1 | element 3 |
| 6 | 303.175 | d6 | air |  |
| 7 | -390.013 | 3.82 | 1.83481 / 42.7 | element 4 |
| 8 | -22.157 | 1.13 | 1.85478 / 24.8 | element 5 |
| 9 | -43.655 | 2.83 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | 17.738 | 5 | 1.62012 / 49.5 | element 6 |
| 12 | -24.982 | 1.04 | 1.72916 / 54.7 | element 7 |
| 13 | -126.82 | 0.62 | air |  |
| 14 | -36.879 | 1.3 | 1.63636 / 35.4 | element 8 |
| 15 | 22.093 | 2.12 | air |  |
| 16 | 20.258 | 8 | 1.497 / 81.5 | element 9, asphere |
| 17 | -23.259 | d17 | air | asphere |
| 18 | 23.181 | 0.8 | 1.834 / 37.2 | element 10 |
| 19 | 16.379 | 8.72 | air |  |
| 20 | -38.27 | 2 | 1.5311 / 55.9 | element 11, asphere |
| 21 | -1000.082 | d21 | air | asphere |
| 22 | -94.189 | 3.24 | 1.90043 / 37.4 | element 12 |
| 23 | -44.336 | 12.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | 4.03365E-05 | 2.61305E-07 | 4.93537E-09 |
| 17 | 0 | 1.07782E-04 | 1.53281E-07 | 1.05584E-08 |
| 20 | 0 | -8.22161E-05 | -2.0623E-07 | -1.64392E-09 |
| 21 | 0 | -8.59697E-05 | -2.0179E-08 | -5.63818E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.68 | mm | 0.0507 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.54 deg, position 1 | 17.95 | mm | 0.359 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 28.46 | mm | 0.114 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.68 | mm | 0.0507 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 37.19 deg, position 2 | 19.62 | mm | 0.392 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 39 | mm | 0.156 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.68 | mm | 0.0507 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 29.03 deg, position 3 | 20.75 | mm | 0.415 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
