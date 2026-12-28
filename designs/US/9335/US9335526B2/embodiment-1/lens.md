# Zoom lens, 16 elements, 12.42 to 96.503 mm, f/4 to 5.8

- lens: US9335526B2/embodiment-1
- source: US9335526B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.42 to 96.503
- f_number: 4 to 5.8
- half_field_deg: 42.13 to 6.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 16 elements and 6 aspheric
surfaces. The focal length is 12.42 to 96.503 mm at f/4 to 5.8, with a half field of 42.13 to 6.27
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d12 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4203 | 4.00036 | 42.1346 | 0.7 | 34.8894 | 15.7802 | 1.6 | 4.9748 |
| 2 | 34.6205 | 5.00034 | 17.3551 | 17.687 | 17.9019 | 3.858 | 3.8322 | 14.6653 |
| 3 | 96.5032 | 5.8003 | 6.2652 | 34.5875 | 1 | 2.0198 | 6.6347 | 13.7024 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.267 | 1.5 | 1.94391 / 25.2 | element 1 |
| 2 | 30.7445 | 10.4852 | 1.55332 / 71.7 | element 2 |
| 3 | -356.2734 | d3 | air | asphere |
| 4 | -169.4421 | 0.1 | 1.51358 / 51.6 | element 3, asphere |
| 5 | -649.9874 | 1 | 1.91082 / 35.2 | element 4 |
| 6 | 14.1085 | 7.3524 | air |  |
| 7 | -32.0388 | 0.6 | 1.91082 / 35.2 | element 5 |
| 8 | 124.1372 | 0.2 | air |  |
| 9 | 43.9842 | 5.0611 | 1.94595 / 18 | element 6 |
| 10 | -47.0572 | 0.55 | 1.91082 / 35.2 | element 7 |
| 11 | -105.0859 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 13.1334 | 4.2953 | 1.54757 / 46.2 | element 8 |
| 14 | -36.4853 | 0.2 | air |  |
| 15 | 28.5081 | 2.2286 | 1.58313 / 59.5 | element 9, asphere |
| 16 | -33.9442 | 0.55 | 1.91082 / 35.2 | element 10 |
| 17 | 16.1043 | 3.9328 | air |  |
| 18 | 17.55 | 6.1636 | 1.58913 / 61.3 | element 11, asphere |
| 19 | -10.0625 | 0.5 | 1.84666 / 23.8 | element 12 |
| 20 | -15.6722 | d20 | air |  |
| 21 | -49.3811 | 2.5976 | 1.99537 / 20.6 | element 13 |
| 22 | -11.0269 | 0.8 | 1.88202 / 37.2 | element 14 |
| 23 | 11.676 | d23 | air | asphere |
| 24 | 41.8689 | 7.239 | 1.58913 / 61.3 | element 15, asphere |
| 25 | -19.129 | 0.7 | 1.98162 / 29.5 | element 16 |
| 26 | -29.2899 | 18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.38459E-06 | -7.07527E-10 | 8.06553E-13 | -5.96314E-16 |
| 4 | 0 | 2.11825E-05 | -1.09394E-07 | 5.3573E-10 | -1.1692E-12 |
| 15 | 0 | -7.12761E-05 | -5.93385E-07 | -3.61088E-09 | 1.71311E-11 |
| 18 | 0 | -6.97061E-05 | 6.71417E-08 | -7.80241E-10 | 1.83379E-11 |
| 23 | 0 | -2.66182E-05 | -3.1729E-07 | -2.3568E-11 | 8.15377E-11 |
| 24 | 0 | 7.62364E-06 | 1.5783E-08 | 8.23188E-11 | -2.12223E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4203 | mm | 0.0497 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.1346 deg, position 1 | 10.0001 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 34.6205 | mm | 0.138 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.3551 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 96.5032 | mm | 0.386 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 18 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.2652 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image.
- **Doubtful value** `bf_1` (calculated 17.9172): printed BF 18.0000; the paraxial focus of the
  table is at 17.917.
