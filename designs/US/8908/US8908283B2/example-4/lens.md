# Zoom lens, 10 elements, 29 to 91.7 mm, f/4.1 to 5.8

- lens: US8908283B2/example-4
- source: US8908283B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 91.7
- f_number: 4.1 to 5.8
- half_field_deg: 38.3 to 13.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging apparatus, and method for
forming image by the optical system". It has 10 elements and one aspheric surface. The focal length
is 29 to 91.7 mm at f/4.1 to 5.8, with a half field of 38.3 to 13.15 degrees. The table gives 3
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 29 | 4.1 | 38.3 | 42.24 | 2.34 | 38.843763 |
| 2 | 50 | 4.5 | 23.4 | 18.27 | 6.68 | 51.225157 |
| 3 | 91.7 | 5.8 | 13.15 | 3.11 | 15.01 | 74.974129 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.2009 | 1.8 | 1.90265 / 35.7 | element 1 |
| 2 | 19.0358 | 8.5 | air |  |
| 3 | 88.6772 | 1.6 | 1.7725 / 49.6 | element 2 |
| 4 | 52.8 | 0.2 | 1.55389 / 38.1 | element 3 |
| 5 | 43.1816 | 2.75 | air | asphere |
| 6 | 30.8314 | 3.5 | 2.14352 / 17.8 | element 4 |
| 7 | 41.6237 | d7 | air |  |
| 8 | 27.2269 | 5.7 | 1.62041 / 60.3 | element 5 |
| 9 | -59.8727 | 1 | 1.801 / 35 | element 6 |
| 10 | -561.2797 | 1.5 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 21.3881 | 6.75 | 1.6516 / 58.5 | element 7 |
| 13 | -34.0769 | 5 | 1.834 / 37.2 | element 8 |
| 14 | 14.8949 | 1.5 | air |  |
| 15 | 27.407 | 4 | 1.58144 / 40.8 | element 9 |
| 16 | -67.019 | d16 | air |  |
| 17 | -78.9307 | 1 | 1.5168 / 64.1 | element 10 |
| 18 | -204.0294 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -3.2368 | -6.1562E-07 | 5.4178E-09 | -2.1299E-10 | 9.1017E-13 | -1.7805E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.85 | mm | 0.155 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.3 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.23 | mm | 0.205 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 91.7 | mm | 0.367 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.98 | mm | 0.3 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
