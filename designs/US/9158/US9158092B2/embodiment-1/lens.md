# Zoom lens, 14 elements, 45.168 to 167.238 mm, f/4.16 to 5.84

- lens: US9158092B2/embodiment-1
- source: US9158092B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45.168 to 167.238
- f_number: 4.16 to 5.84
- half_field_deg: 13.54 to 3.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 14 elements and 3 aspheric
surfaces. The focal length is 45.168 to 167.238 mm at f/4.16 to 5.84, with a half field of 13.54 to
3.63 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 45.1684 | 4.15704 | 13.5369 | 1.9704 | 25.7814 | 2.9764 | 23.0885 | 1.6369 | 14.602537 |
| 2 | 87.7062 | 5.44688 | 6.8993 | 15.2517 | 12.5001 | 6.2268 | 17.7935 | 3.6816 | 14.601138 |
| 3 | 167.2377 | 5.83639 | 3.6302 | 26.9947 | 0.7571 | 2.1414 | 19.9087 | 5.6518 | 14.598947 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.277 | 4.2 | 1.48749 / 70.4 | element 1 |
| 2 | infinity | 0.2 | air |  |
| 3 | 38.426 | 1.2 | 1.801 / 35 | element 2 |
| 4 | 23.093 | 6 | 1.497 / 81.6 | element 3 |
| 5 | 139.112 | d5 | air |  |
| 6 | 400 | 0.6 | 1.8045 / 39.6 | element 4 |
| 7 | 12.142 | 2 | 1.92286 / 20.9 | element 5 |
| 8 | 25.5 | 1.81 | air |  |
| 9 | -43.775 | 0.6 | 1.8042 / 46.5 | element 6 |
| 10 | 67.773 | d10 | air |  |
| 11 | 17.735 | 4.2 | 1.80755 / 40.9 | element 7, asphere |
| 12 | -396.274 | 2 | air | asphere |
| 13 | infinity | 1.7 | air | stop |
| 14 | 75.477 | 0.6 | 1.90366 / 31.3 | element 8 |
| 15 | 11.835 | 3.2 | 1.497 / 81.6 | element 9 |
| 16 | 55.716 | 0.76 | air |  |
| 17 | 21.353 | 3.6 | 1.5825 / 59.4 | element 10, asphere |
| 18 | -21.353 | 0.6 | 1.7552 / 27.5 | element 11 |
| 19 | -34.727 | d19 | air |  |
| 20 | 44.246 | 0.5 | 1.72916 / 54.7 | element 12 |
| 21 | 15.083 | d21 | air |  |
| 22 | -16.274 | 0.7 | 1.72916 / 54.7 | element 13 |
| 23 | -74.534 | d23 | air |  |
| 24 | -147.971 | 3 | 1.84666 / 23.8 | element 14 |
| 25 | -23.425 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -8.988E-06 | -4.12E-08 | 1.296E-10 | -1.179E-11 |
| 12 | 0 | 1.415E-05 | -1.888E-08 | -1.017E-09 | -3.781E-12 |
| 17 | 0 | -1.875E-05 | -7.53E-08 | 2.312E-10 | 1.938E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.1684 | mm | 0.181 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.60331 | mm | 0.0584 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.5369 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 87.7062 | mm | 0.351 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.60288 | mm | 0.0584 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.8993 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 167.2377 | mm | 0.669 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.60312 | mm | 0.0836 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.6302 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
