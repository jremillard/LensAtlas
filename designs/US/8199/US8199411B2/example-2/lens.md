# Zoom lens, 16 elements, 17.5 to 38.79 mm, f/4.1

- lens: US8199411B2/example-2
- source: US8199411B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 38.79
- f_number: 4.1
- half_field_deg: 52 to 28.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped therewith
and method for manufacturing the imaging lens". It has 16 elements and 4 aspheric surfaces. The
focal length is 17.5 to 38.79 mm at f/4.1, with a half field of 52 to 28.75 degrees. The table gives
3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d21 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 17.5 | 4.1 | 52 | 22.34 | 1 | 14.5 | 38.451123 |
| 2 | 24 | 4.1 | 42 | 11.38 | 5.47 | 10.03 | 45.424217 |
| 3 | 38.79 | 4.1 | 28.75 | 1.04 | 12.5 | 3 | 63.388842 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 285.248 | 3.5 | 1.76684 / 46.82 | element 1, asphere |
| 2 | 20.074 | 11.76 | air | asphere |
| 3 | -269.558 | 0.25 | 1.55389 / 38.09 | element 2, asphere |
| 4 | -95.687 | 3.27 | 1.88187 / 40.79 | element 3 |
| 5 | 35.217 | 0.8 | air |  |
| 6 | 33.379 | 9.22 | 1.69871 / 47.23 | element 4 |
| 7 | 22.433 | 5.73 | 1.77318 / 28.06 | element 5 |
| 8 | 276.442 | d8 | air |  |
| 9 | 37.821 | 1.25 | 1.84666 / 23.78 | element 6 |
| 10 | 19.478 | 5.37 | 1.58054 / 49.99 | element 7 |
| 11 | -93.943 | 4.66 | air |  |
| 12 | 41.856 | 2.81 | 1.53389 / 61.7 | element 8 |
| 13 | -107.463 | d13 | air |  |
| 14 | infinity | 2.2 | air | stop |
| 15 | -198.716 | 1 | 1.87595 / 40.93 | element 9 |
| 16 | 48.008 | 2.59 | air |  |
| 17 | -26.534 | 1 | 1.62877 / 43.36 | element 10 |
| 18 | -100.404 | 0.15 | air |  |
| 19 | 110.984 | 4.29 | 1.84521 / 23.81 | element 11 |
| 20 | -20.833 | 1 | 1.83412 / 32.29 | element 12 |
| 21 | -92.619 | d21 | air |  |
| 22 | 27.384 | 7.46 | 1.49782 / 82.51 | element 13 |
| 23 | -81.909 | 0.13 | air |  |
| 24 | 57.701 | 1 | 1.86501 / 30.28 | element 14 |
| 25 | 22.148 | 10.49 | 1.48749 / 70.4 | element 15 |
| 26 | -31.702 | 2.32 | air |  |
| 27 | -24.258 | 1.3 | 1.86465 / 30.12 | element 16 |
| 28 | -49.581 | d28 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 108.078 | 0 | 1.027E-05 | 0 | -1.82E-08 | 0 | 2.717E-11 | -2.444E-14 |
| 2 | -0.117 | -5.384E-05 | 5.585E-06 | -1.386E-06 | 5.799E-08 | 4.592E-10 | -1.131E-10 | 0 |
| 3 | 184.041 | 0 | -1.324E-05 | 0 | 2.165E-08 | 0 | -6.754E-11 | -8.208E-16 |
| 28 | 0.072 | 2.375E-05 | 4.763E-06 | 5.589E-07 | -3.429E-09 | -1.344E-09 | 1.1E-10 | 0 |

| surface | A12 |
|---|---|
| 1 | 1.301E-17 |
| 2 | 0 |
| 3 | 0 |
| 28 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.44 | mm | 0.154 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.41 | mm | 0.182 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 42 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 38.79 | mm | 0.155 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.38 | mm | 0.254 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 28.75 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
