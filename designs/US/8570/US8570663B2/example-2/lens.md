# Zoom lens, 13 elements, 4.58 to 149.95 mm, f/1.6 to 5.6

- lens: US8570663B2/example-2
- source: US8570663B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.58 to 149.95
- f_number: 1.6 to 5.6
- half_field_deg: 33.22 to 1.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the zoom lens". It has 13 elements and 3 aspheric surfaces. The focal length is 4.58 to 149.95
mm at f/1.6 to 5.6, with a half field of 33.22 to 1.15 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 4.58 | 1.6 | 33.22 | 0.5 | 28.52 | 13.02 | 10.2 |
| 2 | 34.85 | 4.64 | 4.92 | 21.03 | 7.98 | 3.53 | 19.69 |
| 3 | 65.14 | 5.2 | 2.64 | 24.82 | 4.2 | 5.46 | 17.76 |
| 4 | 149.95 | 5.6 | 1.15 | 27.52 | 1.5 | 20.82 | 2.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.638 | 0.6 | 2.001 / 29.1 | element 1 |
| 2 | 28.616 | 4.97 | 1.59522 / 67.7 | element 2 |
| 3 | 168.873 | 0.1 | air |  |
| 4 | 31.611 | 4.04 | 1.60311 / 60.6 | element 3 |
| 5 | 254.517 | 0.1 | air |  |
| 6 | 30.512 | 1.78 | 1.72916 / 54.7 | element 4 |
| 7 | 51.697 | d7 | air |  |
| 8 | 28.089 | 0.5 | 2.0033 / 28.3 | element 5 |
| 9 | 5.482 | 3.37 | air |  |
| 10 | -38.11 | 0.45 | 1.91082 / 35.3 | element 6 |
| 11 | 19.346 | 0.15 | air |  |
| 12 | 10.522 | 2.02 | 1.95906 / 17.5 | element 7 |
| 13 | -54.523 | 0.01 | air |  |
| 14 | -54.397 | 0.45 | 1.883 / 40.8 | element 8 |
| 15 | 24.721 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 13.673 | 4.34 | 1.6935 / 53.2 | element 9, asphere |
| 18 | -29.253 | 0.15 | air | asphere |
| 19 | 19.793 | 2.27 | 1.64769 / 33.8 | element 10 |
| 20 | -1062.997 | 0.5 | 2.00069 / 25.5 | element 11 |
| 21 | 11.895 | d21 | air |  |
| 22 | 20.362 | 3.3 | 1.58313 / 59.4 | element 12, asphere |
| 23 | -11.26 | 0.5 | 1.84666 / 23.8 | element 13 |
| 24 | -17.899 | d24 | air |  |
| 25 | infinity | 3 | 1.51633 / 64.1 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|
| 17 | -0.958767 | -1.07235E-05 | 7.10447E-07 | -8.16348E-09 | 4.30432E-09 | 1.82578E-10 | 3.05609E-11 |
| 18 | -11.4281 | -9.28796E-06 | 1.99793E-06 | 0 | 0 | 0 | 0 |
| 22 | -4.89989 | 4.33459E-05 | 0 | -3.18277E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.58 | mm | 0.0183 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 13.18 | mm | 0.0527 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.22 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 34.85 | mm | 0.139 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 22.67 | mm | 0.0907 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.92 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 65.14 | mm | 0.261 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 20.73 | mm | 0.0829 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.64 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 149.95 | mm | 0.6 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.38 | mm | 0.075 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 1.15 deg, position 4 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.87346): the printed height is that without distortion.
- **Doubtful value** `bf_4` (calculated 5.47108): printed BF 5.38 equals the spacings (d24 2.40 +
  3.00/1.51633 + 1.00), but the paraxial focus of the rounded table at f=150 is 5.47.
