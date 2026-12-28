# Zoom lens, 20 elements, 9.27 to 130.952 mm, f/3.59 to 5.68

- lens: US10185130B2/example-2
- source: US10185130B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 130.952
- f_number: 3.59 to 5.68
- half_field_deg: 42.56 to 3.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and method for manufacturing variable magnification optical system". It has 20 elements and
5 aspheric surfaces. The focal length is 9.27 to 130.952 mm at f/3.59 to 5.68, with a half field of
42.56 to 3.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d27 | d33 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.27014 | 3.59 | 42.56336 | 2.00004 | 26.52876 | 1.4996 | 2.49961 | 13.850999 |
| 2 | 35.18344 | 4.79 | 12.24162 | 28.13283 | 8.54977 | 3.51536 | 19.00799 | 13.851656 |
| 3 | 130.95207 | 5.68 | 3.33601 | 49.85756 | 1.50011 | 1.49981 | 34.21187 | 13.851626 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.9227 | 1.635 | 1.90366 / 31.27 | element 1 |
| 2 | 46.4543 | 7.618 | 1.49782 / 82.57 | element 2 |
| 3 | -280.8281 | 0.1 | air |  |
| 4 | 45.6286 | 4.5089 | 1.804 / 46.6 | element 3 |
| 5 | 218.0774 | d5 | air |  |
| 6 | 500 | 0.1 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 201.2901 | 1 | 1.883 / 40.66 | element 5 |
| 8 | 8.9082 | 4.3024 | air |  |
| 9 | -176.6896 | 4.5658 | 1.80809 / 22.74 | element 6 |
| 10 | -10.0014 | 1 | 1.85135 / 40.1 | element 7 |
| 11 | -200.0095 | d11 | air | asphere |
| 12 | infinity | 0.9999 | air | stop |
| 13 | 23.8529 | 1.8095 | 1.58913 / 61.22 | element 8 |
| 14 | 486.6979 | 0.1519 | air |  |
| 15 | 15.8304 | 2.0358 | 1.48749 / 70.31 | element 9 |
| 16 | -215.8847 | 1.8715 | air |  |
| 17 | -29.0336 | 2.6709 | 1.90366 / 31.27 | element 10 |
| 18 | -9.9974 | 1 | 1.80139 / 45.46 | element 11 |
| 19 | 41.4658 | 1.8 | air | asphere |
| 20 | 60.1509 | 3.0715 | 1.59319 / 67.9 | element 12 |
| 21 | -10.4089 | 0.9998 | 2.00069 / 25.46 | element 13 |
| 22 | -16.9605 | 0.0998 | air |  |
| 23 | 489.2464 | 1.6386 | 1.85135 / 40.1 | element 14 |
| 24 | 70.3131 | 5.899 | air | asphere |
| 25 | 15.285 | 1 | 2.001 / 29.14 | element 15 |
| 26 | 10.6499 | 3.7035 | 1.618 / 63.34 | element 16 |
| 27 | -78.8215 | d27 | air |  |
| 28 | -77.1108 | 1 | 1.883 / 40.66 | element 17 |
| 29 | 19.2328 | 1.7995 | air |  |
| 30 | -28.7053 | 1 | 1.90265 / 35.73 | element 18 |
| 31 | -58.4684 | 0.2013 | air |  |
| 32 | 27.7625 | 2.4973 | 1.69895 / 30.13 | element 19 |
| 33 | -42.909 | d33 | air |  |
| 34 | -45.3546 | 0.9996 | 1.58313 / 59.44 | element 20 |
| 35 | -30.7592 | d35 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -9.7454 | 2.25905E-05 | 1.19617E-07 | -4.53045E-09 | 3.58335E-11 | -1.0604E-13 |
| 11 | 10 | -5.72909E-05 | -2.83675E-07 | -4.14714E-10 | -6.09625E-11 | 0 |
| 19 | 0 | -9.91318E-06 | -1.59863E-07 | 6.78573E-09 | -5.85391E-11 | 0 |
| 24 | 0 | 4.62032E-05 | 1.66004E-07 | 1.04366E-09 | -3.63478E-11 | 0 |
| 35 | 0 | 4.27991E-05 | 5.83932E-08 | -3.84157E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27014 | mm | 0.0371 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.8509 | mm | 0.0554 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.56336 deg, position 1 | 8 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 35.18344 | mm | 0.141 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.85172 | mm | 0.0554 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 130.95207 | mm | 0.524 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.85176 | mm | 0.0655 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
