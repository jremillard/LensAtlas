# Zoom lens, 13 elements, 4.65 to 70.498 mm, f/3.39 to 6.1

- lens: US8379114B2/embodiment-6
- source: US8379114B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.65 to 70.498
- f_number: 3.39 to 6.1
- half_field_deg: 42.35 to 3.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 13 elements and 8 aspheric surfaces. The focal length is 4.65 to 70.498 mm at f/3.39 to 6.1,
with a half field of 42.35 to 3.11 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.65 | 3.39068 | 42.3492 | 0.3 | 17.6999 | 1.4677 | 5.5904 | 4.297 | 0.494366 |
| 2 | 18.5999 | 4.71336 | 11.9249 | 11.549 | 5.1424 | 10.1832 | 2.5771 | 7.3103 | 0.51125 |
| 3 | 70.4984 | 6.10116 | 3.1092 | 22.2968 | 0.8542 | 15.7126 | 7.3873 | 2.5001 | 0.466029 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.7519 | 2.6565 | 1.497 / 81.6 | element 1 |
| 2 | -58.7464 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | -58.7464 | 0.75 | 2.00272 / 19.3 | element 3 |
| 4 | -134.8674 | 0.15 | air |  |
| 5 | 27.1946 | 1.573 | 1.6968 / 55.5 | element 4 |
| 6 | 83.0216 | d6 | air |  |
| 7 | 28.896 | 0.3 | 1.85135 / 40.1 | element 5, asphere |
| 8 | 5.1571 | 3.7895 | air | asphere |
| 9 | -7.9388 | 0.3 | 1.713 / 53.9 | element 6 |
| 10 | -256.7258 | 0.15 | air |  |
| 11 | 27.6294 | 1.2145 | 1.94595 / 18 | element 7 |
| 12 | -33.2046 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 4.908 | 3.0747 | 1.52501 / 70.3 | element 8, asphere |
| 15 | -13.2456 | 0.7879 | air | asphere |
| 16 | -17.7887 | 1.0934 | 1.6968 / 55.5 | element 9 |
| 17 | -6.5943 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -6.5943 | 0.4 | 1.684 / 31.3 | element 11 |
| 19 | 22.6077 | d19 | air | asphere |
| 20 | 63.006 | 0.5 | 1.684 / 31.3 | element 12 |
| 21 | 15.88 | d21 | air | asphere |
| 22 | 11.6645 | 1.9196 | 1.52501 / 70.3 | element 13, asphere |
| 23 | -68.0018 | d23 | air | asphere |
| 24 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.99668E-04 | 8.31248E-06 | -1.61821E-07 | 9.42854E-10 | 0 |
| 8 | 0 | -3.69464E-04 | -1.9487E-05 | 1.80882E-06 | -6.49892E-08 | 0 |
| 14 | 0 | -2.42537E-04 | -1.73202E-05 | 1.99941E-07 | -5.74143E-08 | 0 |
| 15 | 0 | 3.5331E-04 | -2.15028E-05 | 6.83562E-07 | 0 | 0 |
| 19 | 0 | 1.76798E-03 | 1.01479E-04 | -2.20701E-08 | 5.30247E-07 | 0 |
| 21 | 0 | -3.44609E-06 | 3.37595E-06 | -1.52317E-08 | -1.18245E-09 | 0 |
| 22 | 0 | -5.97461E-04 | 2.829E-05 | -1.54049E-06 | 2.96146E-08 | -7.59166E-10 |
| 23 | 0 | -6.67729E-04 | 2.20877E-05 | -9.57433E-07 | -3.56583E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.65 | mm | 0.0186 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49473 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.3492 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 18.5999 | mm | 0.0744 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51212 | mm | 0.0093 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.9249 deg, position 2 | 3.902 | mm | 0.078 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 70.4984 | mm | 0.282 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.46799 | mm | 0.0352 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.1092 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
