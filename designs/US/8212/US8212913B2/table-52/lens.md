# Zoom lens, 12 elements, 4.752 to 83.973 mm, f/2.92 to 4.37

- lens: US8212913B2/table-52
- source: US8212913B2
- example: Table 52, TABLE-US-00052 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.752 to 83.973
- f_number: 2.92 to 4.37
- half_field_deg: 38.55 to 2.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 4 aspheric surfaces. The focal length is 4.752 to 83.973 mm at f/2.92 to
4.37, with a half field of 38.55 to 2.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7524 | 2.91562 | 38.5454 | 0.6 | 29.6525 | 6.2287 | 5.5385 | 0.871963 |
| 2 | 33.0032 | 3.50436 | 6.2547 | 26.3784 | 3.5682 | 7.7696 | 11.4942 | 0.849158 |
| 3 | 83.9726 | 4.37235 | 2.4246 | 33.7301 | 1.2833 | 18.7938 | 3.3117 | 0.867437 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.86281 | 1.15 | 1.84666 / 23.8 | element 1 |
| 2 | 33.24858 | 5.1648 | 1.497 / 81.6 | element 2 |
| 3 | -658.43417 | 0.15 | air |  |
| 4 | 31.59626 | 3.245 | 1.62299 / 58.1 | element 3 |
| 5 | 73.16804 | d5 | air |  |
| 6 | 62.19494 | 0.7 | 1.90366 / 31.3 | element 4 |
| 7 | 7.68819 | 4.3028 | air |  |
| 8 | -25.45386 | 0.8 | 1.66547 / 55.2 | element 5, asphere |
| 9 | 27.04745 | 0.9837 | air | asphere |
| 10 | 17.54224 | 2.1196 | 1.92286 / 20.9 | element 6 |
| 11 | -63.29959 | 0.55 | 1.83481 / 42.7 | element 7 |
| 12 | 63.67954 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 8.17821 | 1.5446 | 1.6968 / 55.5 | element 8 |
| 15 | 50.15175 | 2.8527 | air |  |
| 16 | 10.58685 | 1.5808 | 1.66547 / 55.2 | element 9, asphere |
| 17 | -17.29764 | 0.4492 | 1.71736 / 29.5 | element 10 |
| 18 | 6.92061 | d18 | air |  |
| 19 | 14.4209 | 2.8874 | 1.60602 / 57.4 | element 11, asphere |
| 20 | -11.35612 | 0.5498 | 1.68893 / 31.2 | element 12 |
| 21 | -38.87902 | d21 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 3.62421E-04 | -5.46018E-06 | -2.08666E-08 | 3.38209E-10 |
| 9 | 0 | 3.04145E-04 | -5.70366E-06 | -4.84756E-08 | 8.9491E-10 |
| 16 | 0 | -4.47482E-04 | 1.76247E-06 | -1.13759E-06 | 3.42796E-08 |
| 19 | 0 | -1.10092E-05 | 1.76768E-06 | -2.44426E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7524 | mm | 0.019 | printed | TABLE-US-00052 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.87187 | mm | 0.006 | printed | TABLE-US-00052 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5454 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00052 or the text next to it |
| f_2 | focal length | position 2 | 33.0032 | mm | 0.132 | printed | TABLE-US-00052 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.84904 | mm | 0.0165 | printed | TABLE-US-00052 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.2547 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00052 or the text next to it |
| f_3 | focal length | position 3 | 83.9726 | mm | 0.336 | printed | TABLE-US-00052 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.86742 | mm | 0.042 | printed | TABLE-US-00052 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.4246 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00052 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
