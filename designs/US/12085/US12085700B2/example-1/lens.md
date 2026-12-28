# Zoom lens, 13 elements, 16.553 to 33.878 mm, f/4.12

- lens: US12085700B2/example-1
- source: US12085700B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.553 to 33.878
- f_number: 4.12
- half_field_deg: 53.57 to 33.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging optical
system, image capture device, and camera system". It has 13 elements and 5 aspheric surfaces. The
focal length is 16.553 to 33.878 mm at f/4.12, with a half field of 53.57 to 33.19 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d17 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 16.5534 | 4.12005 | 53.5677 | 27.6237 | 1 | 8.0528 | 17.509255 |
| 2 | 24.1174 | 4.10925 | 42.3525 | 11.5454 | 0.9291 | 8.6826 | 25.976951 |
| 3 | 33.8782 | 4.12028 | 33.1898 | 1.9767 | 0.1511 | 10.1353 | 37.664132 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.3031 | 2.3 | 1.69144 / 53.6 | element 1 |
| 2 | 18.8849 | 9.3 | air |  |
| 3 | 41.15 | 1.75 | 1.71181 / 52.5 | element 2 |
| 4 | 20.2786 | 0.07 | 1.51122 / 59.6 | element 3 |
| 5 | 14.437 | 11.04 | air | asphere |
| 6 | -30.4617 | 1.2 | 1.48749 / 70.4 | element 4 |
| 7 | -42.8307 | 0.23 | air |  |
| 8 | 49.248 | 3.9 | 1.7296 / 26.2 | element 5 |
| 9 | -2541.0738 | d9 | air |  |
| 10 | 22.9021 | 5.8 | 1.57469 / 56 | element 6, asphere |
| 11 | -51.3183 | 2.83 | air | asphere |
| 12 | infinity | 4.75 | air | stop |
| 13 | 64.0609 | 0.8 | 1.90698 / 30.3 | element 7 |
| 14 | 10.5553 | 5 | 1.497 / 81.6 | element 8 |
| 15 | 96.1258 | 3.55 | air |  |
| 16 | 269.4121 | 4.2 | 1.58133 / 46.5 | element 9, asphere |
| 17 | -16.9007 | d17 | air | asphere |
| 18 | 57.2983 | 3.25 | 1.84666 / 23.8 | element 10 |
| 19 | -39.6961 | 1 | 1.8104 / 33.1 | element 11 |
| 20 | 24.8695 | d20 | air |  |
| 21 | 35.8528 | 6 | 1.48749 / 70.4 | element 12 |
| 22 | -47.9156 | 1.2 | 1.91082 / 35.2 | element 13 |
| 23 | 132.4575 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | -0.860744 | -1.09058E-05 | -3.39948E-08 | -7.35568E-11 | 1.89948E-13 | -8.19926E-16 | 0 |
| 10 | 0 | -1.01233E-05 | -8.60053E-08 | 2.86697E-09 | -2.94258E-11 | 1.68258E-13 | 0 |
| 11 | 0 | 1.58943E-05 | 2.92108E-08 | -5.38824E-10 | 3.70371E-11 | -4.51108E-13 | 2.42691E-15 |
| 16 | 0 | -2.3515E-05 | 1.19948E-07 | -3.24297E-09 | 1.40767E-11 | 2.15242E-13 | -2.59066E-15 |
| 17 | 0 | -1.50992E-05 | -8.96894E-08 | -2.74366E-09 | 2.94693E-11 | -3.11976E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5534 | mm | 0.0662 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.50941 | mm | 0.07 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.5677 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.1174 | mm | 0.0965 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.97712 | mm | 0.104 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 33.8782 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.66432 | mm | 0.151 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
