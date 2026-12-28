# Zoom lens, 13 elements, 14.42 to 67.899 mm, f/3.6 to 5.77

- lens: US8934177B2/embodiment-5
- source: US8934177B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.42 to 67.899
- f_number: 3.6 to 5.77
- half_field_deg: 39.82 to 8.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Managment Co., Ltd from the patent "Zoom lens system,
interchangeable lens apparatus and camera system". It has 13 elements and 4 aspheric surfaces. The
focal length is 14.42 to 67.899 mm at f/3.6 to 5.77, with a half field of 39.82 to 8.87 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.4199 | 3.605 | 39.8162 | 1 | 29.6722 | 3.1 | 6.4926 | 14.94874 |
| 2 | 31.2913 | 5.15031 | 19.272 | 8.8452 | 14.1124 | 5.2578 | 12.0491 | 14.948371 |
| 3 | 67.8989 | 5.7691 | 8.8722 | 17.2839 | 2.1055 | 9.0132 | 11.8621 | 14.94668 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.9739 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 22.4366 | 8.3343 | 1.72916 / 54.7 | element 2 |
| 3 | 418.6981 | 0.1 | 1.5134 / 52.9 | element 3 |
| 4 | 567.3053 | d4 | air | asphere |
| 5 | 249.4269 | 1.15 | 1.91082 / 35.2 | element 4 |
| 6 | 11.7997 | 5.4453 | air |  |
| 7 | -32.3106 | 0.85 | 1.6968 / 55.5 | element 5 |
| 8 | 46.0367 | 0.15 | air |  |
| 9 | 24.3143 | 2.2822 | 1.94595 / 18 | element 6 |
| 10 | 105.2709 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 10.4826 | 2.3641 | 1.71736 / 29.5 | element 7 |
| 13 | 15.5764 | 0.15 | air |  |
| 14 | 11.7408 | 0.5 | 1.90366 / 31.3 | element 8 |
| 15 | 6.8861 | 4.4306 | 1.5067 / 70.5 | element 9 |
| 16 | 106.2031 | 2.2009 | air | asphere |
| 17 | 33.3577 | 2.9144 | 1.587 / 59.6 | element 10, asphere |
| 18 | -10.9261 | 0.5 | 1.8061 / 33.3 | element 11 |
| 19 | -18.905 | d19 | air |  |
| 20 | 889.5767 | 0.6 | 1.8045 / 39.6 | element 12 |
| 21 | 11.7812 | d21 | air |  |
| 22 | 54.3366 | 4.0132 | 1.5067 / 70.5 | element 13 |
| 23 | -40.4859 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 1.57162E-06 | 0 |
| 16 | 0 | 1.51023E-04 | 0 |
| 17 | 0 | -2.1882E-05 | -9.64599E-08 |
| 23 | 0 | -2.16478E-05 | -1.1638E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4199 | mm | 0.0577 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.95 | mm | 0.0598 | printed | TABLE-US-00019 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.8162 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 31.2913 | mm | 0.125 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.95 | mm | 0.0598 | printed | TABLE-US-00019 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.272 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 67.8989 | mm | 0.272 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.95 | mm | 0.0598 | printed | TABLE-US-00019 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.8722 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
