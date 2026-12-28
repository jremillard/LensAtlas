# Zoom lens, 18 elements, 16.4 to 34 mm, f/2.82 to 2.87

- lens: US10606047B2/example-8
- source: US10606047B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.82 to 2.87
- half_field_deg: 53.7 to 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 18 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.82 to 2.87, with a half field of
53.7 to 30.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.82 | 53.7 | 24.76 | 3 | 10.436 | 39.319 |
| 2 | 24.5 | 2.94 | 39.4 | 10.384 | 13.194 | 5.904 | 46.677 |
| 3 | 34 | 2.87 | 30.2 | 2.515 | 18.503 | 1.2 | 60.163 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.11493 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 18.50197 | 15.261 | air | asphere |
| 3 | -116.4755 | 1.7 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 99.79733 | 2.879 | air |  |
| 5 | -111.98406 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 50.34852 | 1.2 | air |  |
| 7 | 48.79982 | 5.385 | 1.7552 / 27.6 | element 4 |
| 8 | -178.95096 | d8 | air |  |
| 9 | 65.28171 | 4.673 | 1.64769 / 33.7 | element 5 |
| 10 | -174.54058 | 0.1 | air |  |
| 11 | 48.60726 | 1 | 1.84666 / 23.8 | element 6 |
| 12 | 21.59175 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 70.71902 | 5.472 | air |  |
| 14 | 52.04753 | 6.934 | 1.497 / 81.7 | element 8 |
| 15 | -32.71006 | 1.4 | 1.84666 / 23.8 | element 9 |
| 16 | -47.15395 | d16 | air |  |
| 17 | infinity | 3.263 | air | stop |
| 18 | -39.13637 | 1.3 | 1.90366 / 31.3 | element 10 |
| 19 | 45.27882 | 0.1 | air |  |
| 20 | 44.76406 | 4.806 | 1.84666 / 23.8 | element 11 |
| 21 | -47.87829 | 2 | air |  |
| 22 | -52.7676 | 1.3 | 1.804 / 46.6 | element 12 |
| 23 | 37.74504 | 3.318 | 1.80518 / 25.4 | element 13 |
| 24 | 146.86303 | d24 | air | asphere |
| 25 | 37.72449 | 7.793 | 1.497 / 81.7 | element 14 |
| 26 | -39.14542 | 0.1 | air |  |
| 27 | 98.93544 | 7.448 | 1.497 / 81.7 | element 15 |
| 28 | -28 | 1.5 | 1.7495 / 35.2 | element 16 |
| 29 | 206.14892 | 0.5 | air |  |
| 30 | 59.16975 | 6.27 | 1.497 / 81.7 | element 17 |
| 31 | -61.60359 | 2 | 1.8061 / 41 | element 18 |
| 32 | -100.28613 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.40178E-06 | -8.95764E-13 | -3.96805E-12 | 4.6792E-15 |
| 2 | -1 | 7.02698E-06 | 3.10152E-09 | 4.96276E-11 | -1.3672E-13 |
| 3 | 0 | -4.7976E-06 | 4.18425E-09 | -2.12106E-11 | -4.47103E-14 |
| 24 | 0 | -2.30912E-06 | 3.28341E-10 | 7.64754E-12 | -1.27403E-14 |
| 32 | 0 | 8.57278E-06 | 4.99626E-09 | 2.15301E-12 | 9.13336E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.319 | mm | 0.157 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.7 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 24.5 | mm | 0.098 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.677 | mm | 0.187 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.163 | mm | 0.241 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
