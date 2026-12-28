# Zoom lens, 11 elements, 17.52 to 58.59 mm, f/3.3 to 5.5

- lens: US11073684B2/data-1
- source: US11073684B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.52 to 58.59
- f_number: 3.3 to 5.5
- half_field_deg: 29.71 to 9.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 3 aspheric surfaces. The focal length is 17.52 to 58.59
mm at f/3.3 to 5.5, with a half field of 29.71 to 9.69 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.52 | 3.3 | 29.71 | 1 | 22.16 | 6.5 | 1.35 | 35.15 |
| 2 | 35.37 | 4.63 | 15.79 | 13.15 | 8.55 | 6.83 | 0.91 | 52.16 |
| 3 | 58.59 | 5.5 | 9.69 | 29.09 | 3.81 | 6.4 | 0.78 | 63.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.156 | 1.8 | 1.90366 / 31.3 | element 1 |
| 2 | 36.268 | 7.54 | 1.713 / 53.9 | element 2 |
| 3 | -4672.434 | d3 | air |  |
| 4 | 59.69 | 1.2 | 1.83481 / 42.7 | element 3 |
| 5 | 11.796 | 6.97 | air |  |
| 6 | -30.926 | 1.1 | 1.55332 / 71.7 | element 4, asphere |
| 7 | 26.683 | 0.3 | air |  |
| 8 | 22.131 | 3.21 | 1.85478 / 24.8 | element 5 |
| 9 | 130.703 | d9 | air |  |
| 10 | 330.831 | 1.9 | 1.48749 / 70.2 | element 6 |
| 11 | -41.976 | d11 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | 12.178 | 5.65 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -32.945 | 0.55 | air |  |
| 15 | -44.85 | 1 | 1.91082 / 35.3 | element 8 |
| 16 | 27.804 | 3.05 | air |  |
| 17 | -306.745 | 2.07 | 1.59551 / 39.2 | element 9 |
| 18 | -24.487 | 0.75 | 1.83481 / 42.7 | element 10 |
| 19 | 102.33 | d19 | air |  |
| 20 | 25.065 | 2.34 | 1.58313 / 59.4 | element 11 |
| 21 | -51.815 | d21 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 4.75383E-06 | -2.99582E-08 | -3.56889E-10 |
| 13 | 0 | -1.72486E-05 | -3.11927E-09 | -1.97961E-09 |
| 21 | 0 | 9.34164E-05 | 2.72542E-07 | 1.85157E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.52 | mm | 0.0701 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.15 | mm | 0.141 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.71 deg, position 1 | 10 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35.37 | mm | 0.141 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.16 | mm | 0.209 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.79 deg, position 2 | 10 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 58.59 | mm | 0.234 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.16 | mm | 0.253 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.69 deg, position 3 | 10 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 9.57616), `ih_3` (calculated 10.2123): the printed height
  is that without distortion.
