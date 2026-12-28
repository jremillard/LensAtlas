# Zoom lens, 12 elements, 9.06 to 42.68 mm, f/2.06 to 4.12

- lens: US10761305B2/data-1
- source: US10761305B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.06 to 42.68
- f_number: 2.06 to 4.12
- half_field_deg: 35.52 to 10.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
12 elements and 4 aspheric surfaces. The focal length is 9.06 to 42.68 mm at f/2.06 to 4.12, with a
half field of 35.52 to 10.47 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d16 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.06 | 2.06 | 35.52 | 0.3 | 11.11 | 5.69 | 2.62 | 1.47 | 3.17 | 6.06 |
| 2 | 20.45 | 3.09 | 20.52 | 8.09 | 2.47 | 3.44 | 2.84 | 3.63 | 1.82 | 12.67 |
| 3 | 42.68 | 4.12 | 10.47 | 16.91 | 0.7 | 1.2 | 1.2 | 8.84 | 8.26 | 10.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.748 | 0.8 | 1.94595 / 18 | element 1 |
| 2 | 25.706 | 3.3 | 1.8042 / 46.5 | element 2 |
| 3 | 543.18 | d3 | air |  |
| 4 | 80.064 | 0.7 | 1.77444 / 49.2 | element 3 |
| 5 | 9.248 | 5.71 | air |  |
| 6 | -15.545 | 0.4 | 1.72897 / 54.1 | element 4, asphere |
| 7 | 110.339 | 0.1 | air |  |
| 8 | 41.819 | 1.06 | 1.95906 / 17.5 | element 5 |
| 9 | -138.749 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 13.691 | 3.03 | 1.72933 / 54 | element 6, asphere |
| 12 | -42.93 | 0.1 | air | asphere |
| 13 | 9.121 | 2.43 | 1.815 / 43.9 | element 7 |
| 14 | 34.741 | 0.4 | 1.85478 / 24.8 | element 8 |
| 15 | 6.849 | 2.59 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 30.04 | 1.66 | 1.497 / 81.5 | element 9 |
| 18 | -35.458 | d18 | air |  |
| 19 | -16.381 | 1.77 | 1.48749 / 70.2 | element 10 |
| 20 | -8.842 | 0.4 | 1.83481 / 42.7 | element 11 |
| 21 | -26.61 | d21 | air | asphere |
| 22 | 22.374 | 3.14 | 1.58137 / 52.5 | element 12 |
| 23 | -52.492 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.31742E-05 | -4.55564E-07 | -4.19545E-09 | 9.51074E-11 |
| 11 | 0 | -5.73243E-05 | 2.32783E-07 | 0 | 0 |
| 12 | 0 | 1.51306E-05 | 3.0592E-07 | 1.25557E-09 | -1.61164E-11 |
| 21 | 0 | 4.29039E-05 | -4.64752E-07 | 2.32581E-08 | -4.09714E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.06 | mm | 0.0362 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.06 | mm | 0.0242 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.52 deg, position 1 | 6.47 | mm | 0.129 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 20.45 | mm | 0.0818 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.67 | mm | 0.0507 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.52 deg, position 2 | 7.65 | mm | 0.153 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 42.68 | mm | 0.171 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.31 | mm | 0.0412 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.47 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.62256), `ih_2` (calculated 7.49504): the printed height
  is that without distortion.
