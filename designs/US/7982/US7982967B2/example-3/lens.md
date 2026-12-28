# Zoom lens, 11 elements, 5.15 to 25.96 mm, f/2.77 to 3.96

- lens: US7982967B2/example-3
- source: US7982967B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.15 to 25.96
- f_number: 2.77 to 3.96
- half_field_deg: 34.1 to 8.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5.15 to 25.96
mm at f/2.77 to 3.96, with a half field of 34.1 to 8.49 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.77 | 34.1 | 0.7 | 27.77 | 8.8 | 6.75 | 2.81 | 4.79 | 1.004656 |
| 2 | 13.06 | 4.01 | 16.53 | 11.3 | 14.47 | 1.97 | 6.61 | 4.92 | 11.87 | 1.010587 |
| 3 | 100 | 6 | 2.22 | 44.83 | 2.49 | 1.5 | 14.52 | 15.18 | 7.28 | 0.994163 |
| 4 | 6.69 | 3.2 | 30.09 | 2.28 | 24.09 | 4.95 | 7.12 | 3.83 | 5.68 | 0.988861 |
| 5 | 25.96 | 3.96 | 8.49 | 26.44 | 5.07 | 6.15 | 6.11 | 8.29 | 15.8 | 0.989945 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.094 | 1.3 | 1.8061 / 33.3 | element 1 |
| 2 | 40.231 | 3.6 | 1.497 / 81.5 | element 2 |
| 3 | -295.208 | 0.2 | air |  |
| 4 | 41.905 | 2.6 | 1.63854 / 55.4 | element 3 |
| 5 | 465.512 | d5 | air |  |
| 6 | 215.06 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 7.924 | 3.6 | air |  |
| 8 | -23.615 | 0.7 | 1.83481 / 42.7 | element 5 |
| 9 | 53.407 | 0.2 | air |  |
| 10 | 18.326 | 2 | 1.94595 / 18 | element 6 |
| 11 | 395.445 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.181 | 3 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -123.511 | 2.16 | air | asphere |
| 15 | 22.719 | 0.7 | 1.84666 / 23.9 | element 8 |
| 16 | 9.079 | 0.8 | air |  |
| 17 | 27.197 | 2 | 1.48749 / 70.2 | element 9 |
| 18 | -16.622 | 0.3 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | -33.467 | 1 | 1.48749 / 70.2 | element 10 |
| 21 | 86.922 | d21 | air |  |
| 22 | 17.364 | 2 | 1.48749 / 70.2 | element 11 |
| 23 | 508.631 | d23 | air |  |
| 24 | infinity | 1 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -1.707 | 1.5474E-04 | -2.14388E-07 | 7.69038E-09 |
| 14 | -10.9201 | 6.10142E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.45 | mm | 0.0258 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.1 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 13.06 | mm | 0.0522 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.53 | mm | 0.0541 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.53 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.94 | mm | 0.05 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.22 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 6.69 | mm | 0.0268 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 7.34 | mm | 0.0294 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 30.09 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 25.96 | mm | 0.104 | printed | TABLE-US-00003 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 17.46 | mm | 0.0698 | printed | TABLE-US-00003 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 8.49 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.07081), `ih_4` (calculated 3.55673): the printed height
  is that without distortion.
