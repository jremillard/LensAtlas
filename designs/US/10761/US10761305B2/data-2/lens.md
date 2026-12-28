# Zoom lens, 13 elements, 9.06 to 42.5 mm, f/1.85 to 2.88

- lens: US10761305B2/data-2
- source: US10761305B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.06 to 42.5
- f_number: 1.85 to 2.88
- half_field_deg: 35.52 to 10.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 9.06 to 42.5 mm at f/1.85 to 2.88, with a
half field of 35.52 to 10.52 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d12 | d18 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.06 | 1.85 | 35.52 | 0.3 | 11.22 | 5.52 | 3.18 | 0.89 | 3.76 | 4.58 |
| 2 | 19.98 | 2.5 | 20.96 | 7.15 | 2.94 | 3.36 | 1.42 | 4.23 | 3.24 | 10.07 |
| 3 | 42.5 | 2.88 | 10.52 | 15.05 | 0.7 | 1.2 | 1.2 | 9.14 | 7.74 | 7.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.21 | 0.8 | 1.94595 / 18 | element 1 |
| 2 | 21.256 | 3.83 | 1.8042 / 46.5 | element 2 |
| 3 | 150.202 | d3 | air |  |
| 4 | 63.578 | 0.7 | 1.88202 / 37.2 | element 3 |
| 5 | 9.748 | 4.42 | air | asphere |
| 6 | -37.766 | 0.4 | 1.88202 / 37.2 | element 4 |
| 7 | 22.94 | 0.1 | air |  |
| 8 | 20.324 | 1.8 | 1.95906 / 17.5 | element 5 |
| 9 | -68.337 | 0.91 | air |  |
| 10 | -16.009 | 0.4 | 1.7725 / 49.6 | element 6 |
| 11 | -40.867 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 14.347 | 3.82 | 1.71505 / 54.7 | element 7, asphere |
| 14 | -31.882 | 0.1 | air | asphere |
| 15 | 13.881 | 3.03 | 1.7725 / 49.6 | element 8 |
| 16 | -99.86 | 0.4 | 1.85478 / 24.8 | element 9 |
| 17 | 10.916 | 3.69 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 28.578 | 4.68 | 1.59522 / 67.7 | element 10 |
| 20 | -7.281 | 0.4 | 1.72916 / 54.7 | element 11 |
| 21 | -21.269 | d21 | air |  |
| 22 | -12.81 | 0.4 | 1.72916 / 54.7 | element 12 |
| 23 | -52.805 | d23 | air |  |
| 24 | 25.826 | 2.18 | 1.85135 / 40.1 | element 13, asphere |
| 25 | 989.614 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 7.75867E-06 | 1.03138E-06 | -3.15169E-08 | 5.7378E-10 |
| 13 | 0 | -4.68525E-05 | 1.15717E-07 | 0 | 0 |
| 14 | 0 | 4.23102E-05 | 4.09057E-10 | 2.49087E-09 | -1.77132E-11 |
| 24 | 0 | -1.40091E-05 | 2.07206E-07 | -7.68794E-10 | 1.07827E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.06 | mm | 0.0362 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.58 | mm | 0.0183 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.52 deg, position 1 | 6.47 | mm | 0.129 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 19.98 | mm | 0.0799 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.07 | mm | 0.0403 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.96 deg, position 2 | 7.65 | mm | 0.153 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 42.5 | mm | 0.17 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.43 | mm | 0.0297 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.52 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.59519), `ih_2` (calculated 7.35911), `ih_3` (calculated
  8.05329): the printed height is that without distortion.
