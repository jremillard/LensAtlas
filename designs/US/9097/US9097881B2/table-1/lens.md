# Zoom lens, 11 elements, 10.3 to 29.1 mm, f/3.57 to 5.8

- lens: US9097881B2/table-1
- source: US9097881B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 29.1
- f_number: 3.57 to 5.8
- half_field_deg: 39.78 to 15.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus and method for
manufacturing zoom lens system". It has 11 elements and 4 aspheric surfaces. The focal length is
10.3 to 29.1 mm at f/3.57 to 5.8, with a half field of 39.78 to 15.82 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 10.3 | 3.57 | 39.78 | 22.27046 | 19.7396 |
| 2 | 17.3 | 4.27 | 25.65 | 9.23047 | 28.11827 |
| 3 | 29.1 | 5.8 | 15.82 | 1.45 | 42.2423 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.4021 | 1.3 | 1.851348 / 40.1 | element 1 |
| 2 | 9.466 | 5.1881 | air | asphere |
| 3 | 106.6621 | 1 | 1.882997 / 40.76 | element 2 |
| 4 | 12.492 | 1.753 | air |  |
| 5 | 18.3528 | 1.7749 | 1.84666 / 23.78 | element 3 |
| 6 | 28.948 | 0.6457 | air |  |
| 7 | 17.1399 | 2.0751 | 1.80809 / 22.79 | element 4 |
| 8 | 32.7787 | d8 | air |  |
| 9 | 15.0062 | 0.8 | 1.83441 / 37.28 | element 5, asphere |
| 10 | 9.931 | 1.7 | 1.741 / 52.67 | element 6 |
| 11 | 36.5917 | 4.237 | air |  |
| 12 | 20.2806 | 1.2433 | 1.58913 / 61.25 | element 7, asphere |
| 13 | 519.9944 | 0.8 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 33.1718 | 2.0873 | 1.6172 / 54.01 | element 8 |
| 16 | -13.7 | 1 | 1.740769 / 27.78 | element 9 |
| 17 | -47.2996 | 1.8086 | air |  |
| 18 | -12.0144 | 0.8 | 1.834 / 37.16 | element 10 |
| 19 | 10.7146 | 3.3683 | 1.730766 / 40.5 | element 11 |
| 20 | -14.3627 | d20 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.8688 | 2.2426E-04 | -1.1858E-07 | 2.0865E-09 | 0 |
| 9 | 0.5382 | -4.3414E-05 | 1.8507E-08 | -3.1873E-08 | 9.2225E-10 |
| 12 | 0 | 6.9511E-05 | 8.0932E-07 | -2.7525E-09 | 0 |
| 20 | 0 | 7.5377E-05 | 6.6313E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.78 deg, position 1 | 8.25 | mm | 0.165 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.74 | mm | 0.079 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.3 | mm | 0.0692 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.65 deg, position 2 | 8.25 | mm | 0.165 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.12 | mm | 0.112 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.82 deg, position 3 | 8.25 | mm | 0.165 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.24 | mm | 0.169 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses, distance to the image.
