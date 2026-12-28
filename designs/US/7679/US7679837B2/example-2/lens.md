# Zoom lens, 14 elements, 4.582 to 109.76 mm, f/2.88 to 4.42

- lens: US7679837B2/example-2
- source: US7679837B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.582 to 109.76
- f_number: 2.88 to 4.42
- half_field_deg: 39.48 to 1.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom optical system, image pickup device,
and digital apparatus". It has 14 elements and 6 aspheric surfaces. The focal length is 4.582 to
109.76 mm at f/2.88 to 4.42, with a half field of 39.48 to 1.85 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.582 | 2.88 | 39.485 | 0.74 | 22.616 | 1.534 | 2.07 | 0.606516 |
| 2 | 22.435 | 3.878 | 8.9435 | 26.284 | 5.936 | 9.878 | 7.559 | 0.599397 |
| 3 | 109.76 | 4.422 | 1.852 | 57.152 | 2 | 1.533 | 20.326 | 0.593901 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.747 | 1.6 | 1.883 / 40.8 | element 1 |
| 2 | 39.993 | 6.157 | 1.48749 / 70.5 | element 2 |
| 3 | -38695.242 | 0.1 | air |  |
| 4 | 40.756 | 4.893 | 1.497 / 81.6 | element 3 |
| 5 | 544.482 | d5 | air |  |
| 6 | 27.433 | 1.015 | 1.92286 / 20.9 | element 4 |
| 7 | 10.217 | 3.42 | air |  |
| 8 | 38.545 | 1.02 | 1.90366 / 31.3 | element 5 |
| 9 | 16.192 | 2.823 | air |  |
| 10 | -26.078 | 0.8 | 1.757 / 47.7 | element 6 |
| 11 | 11.485 | 3.83 | 1.92286 / 20.9 | element 7 |
| 12 | -24.62 | 2.56 | air |  |
| 13 | -9.701 | 0.8 | 1.6935 / 53.2 | element 8, asphere |
| 14 | -31.564 | d14 | air |  |
| 15 | infinity | 1.3 | air | stop |
| 16 | 9.226 | 3.89 | 1.58913 / 61.2 | element 9, asphere |
| 17 | -58.849 | 1.991 | air |  |
| 18 | 195.188 | 1.817 | 1.80518 / 25.5 | element 10 |
| 19 | 11.236 | 2.437 | 1.497 / 81.6 | element 11 |
| 20 | -24.672 | 2.338 | air |  |
| 21 | 22.369 | 5.052 | 1.53048 / 55.7 | element 12, asphere |
| 22 | 23.59 | d22 | air | asphere |
| 23 | 39.555 | 0.617 | 1.53048 / 55.7 | element 13, asphere |
| 24 | 17.929 | d24 | air | asphere |
| 25 | 19.13 | 1.723 | 1.54814 / 45.8 | element 14 |
| 26 | 1213.16 | 2.008 | air |  |
| 27 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 28 | infinity | 0.1 | air |  |
| 29 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 5.2401E-05 | -6.8147E-07 | 4.923E-08 | -7.9254E-10 |
| 16 | 0 | -1.4397E-04 | -4.9165E-07 | -1.546E-08 | 1.0397E-11 |
| 21 | 0 | -5.1585E-04 | -7.5192E-06 | -3.0845E-08 | 5.6477E-10 |
| 22 | 0 | -3.3634E-04 | -6.739E-06 | 2.7337E-07 | -2.6726E-09 |
| 23 | 0 | 7.5444E-05 | -5.133E-06 | 6.5022E-07 | -3.0721E-08 |
| 24 | 0 | 9.142E-05 | -6.0334E-06 | 7.4282E-07 | -3.5901E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.582 | mm | 0.0183 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.607 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.485 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 22.435 | mm | 0.0897 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.601 | mm | 0.0112 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.9435 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 109.76 | mm | 0.439 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.601 | mm | 0.0549 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.852 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
