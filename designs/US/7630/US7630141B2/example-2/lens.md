# Zoom lens, 11 elements, 6 to 79.99 mm, f/3.34 to 4.95

- lens: US7630141B2/example-2
- source: US7630141B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 79.99
- f_number: 3.34 to 4.95
- half_field_deg: 30.9 to 2.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the zoom lens". It has 11 elements and one aspheric surface. The focal length is 6 to 79.99 mm at
f/3.34 to 4.95, with a half field of 30.9 to 2.6 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 3.34 | 30.9 | 0.8 | 24.53 | 2.16 | 2.63 | 5.1 | 4.987262 |
| 2 | 21.9 | 3.84 | 9.3 | 18.73 | 7.94 | 2.31 | 3.73 | 10.13 | 4.984775 |
| 3 | 79.99 | 4.95 | 2.6 | 30.24 | 1.69 | 5.57 | 15.27 | 1.92 | 4.985474 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.4429 | 1.1 | 1.805181 / 25.4 | element 1 |
| 2 | 24.2372 | 3.3 | 1.48749 / 70.2 | element 2 |
| 3 | 110.4237 | 0.2 | air |  |
| 4 | 32.7375 | 2.5 | 1.696797 / 55.5 | element 3 |
| 5 | 153.202 | d5 | air |  |
| 6 | 26.3687 | 0.8 | 1.804 / 46.6 | element 4 |
| 7 | 6.5704 | 3.8934 | air |  |
| 8 | -18.9046 | 0.7 | 1.603112 / 60.6 | element 5 |
| 9 | 26.4998 | 0.7 | air |  |
| 10 | 13.7742 | 1.6 | 1.92286 / 18.9 | element 6 |
| 11 | 30.6924 | d11 | air |  |
| 12 | infinity | 2.2 | air | stop |
| 13 | 9.2003 | 3 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -61.1241 | 2.4 | air |  |
| 15 | 25.9673 | 0.7 | 1.84666 / 23.9 | element 8 |
| 16 | 8.7391 | 0.8 | air |  |
| 17 | 25.1623 | 2 | 1.48749 / 70.2 | element 9 |
| 18 | -21.3178 | d18 | air |  |
| 19 | 38.4933 | 1 | 1.48749 / 70.2 | element 10 |
| 20 | 22 | d20 | air |  |
| 21 | 13.4 | 2 | 1.48749 / 70.2 | element 11 |
| 22 | -175.172 | d22 | air |  |
| 23 | infinity | 0.8 | 1.49831 / 65.1 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -2.49846 | 2.27368E-04 | -6.59585E-07 | -9.99386E-08 | 3.92484E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.62 | mm | 0.0425 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.9 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 21.9 | mm | 0.0876 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.65 | mm | 0.0626 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.3 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 79.99 | mm | 0.32 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.45 | mm | 0.04 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.6 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful values** `ih_1` (calculated 3.4491), `ih_3` (calculated 3.67354): the printed height is
  that without distortion.
