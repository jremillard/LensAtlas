# Zoom lens, 10 elements, 9.38 to 24.48 mm, f/1.86 to 2.94

- lens: US11789246B2/table-11
- source: US11789246B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.38 to 24.48
- f_number: 1.86 to 2.94
- half_field_deg: 50.38 to 23.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 10 elements and 8 aspheric surfaces. The focal length is 9.38
to 24.48 mm at f/1.86 to 2.94, with a half field of 50.38 to 23.74 degrees. The table gives 3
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d15 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.38 | 1.86 | 50.38 | 33.01 | 6.657 | 2.696 | 7.976 | 6.827 | 1.991198 |
| 2 | 15.16 | 2.38 | 37.06 | 18.064 | 0.798 | 6.57 | 11.448 | 6.827 | 1.989752 |
| 3 | 24.48 | 2.94 | 23.74 | 4.518 | 1.217 | 12.337 | 16.533 | 7.124 | 1.988543 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.239 | 1.88 | 1.6935 / 53.2 | element 1 |
| 2 | 12.699 | 12.475 | air | asphere |
| 3 | -54.916 | 1.389 | 1.5891 / 61.1 | element 2 |
| 4 | 59.14 | 0.358 | air | asphere |
| 5 | 32.753 | 3.4 | 2.0007 / 25.5 | element 3 |
| 6 | 102.675 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 20.263 | 4.216 | 1.7433 / 49.3 | element 4, asphere |
| 9 | -176.689 | 2.733 | air | asphere |
| 10 | 29.309 | 3.264 | 1.5932 / 67.9 | element 5 |
| 11 | -58.729 | 0.952 | 1.738 / 32.3 | element 6 |
| 12 | 15.058 | 3.672 | air |  |
| 13 | 25.588 | 0.952 | 1.7283 / 28.4 | element 7 |
| 14 | 19.04 | 4.216 | 1.4971 / 81.5 | element 8 |
| 15 | -24.342 | d15 | air | asphere |
| 16 | -192.356 | 1.174 | 1.7433 / 49.3 | element 9, asphere |
| 17 | 45.297 | d17 | air | asphere |
| 18 | 33.938 | 3.689 | 1.7738 / 47.2 | element 10, asphere |
| 19 | -310.68 | d19 | air |  |
| 20 | infinity | 2.888 | 1.5168 / 63.8 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.929 | 1.658E-05 | 2.222E-08 | 3.902E-11 | -4.443E-14 |
| 4 | 0 | 1.081E-05 | 6.893E-09 | 3.858E-11 | -2.974E-14 |
| 8 | -0.195 | -4.971E-06 | 1.821E-08 | 0 | 0 |
| 9 | 0 | 1.321E-05 | 9.53E-09 | 0 | 0 |
| 15 | 0 | 1.19E-05 | 5.55E-08 | -4.859E-10 | 2.837E-12 |
| 16 | 0 | 9.045E-06 | 2.238E-07 | 0 | 0 |
| 17 | 0 | 1.927E-05 | 2.308E-07 | -5.111E-10 | 4.618E-12 |
| 18 | 0 | -4.452E-06 | 1.587E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.38 | mm | 0.0375 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.99 | mm | 0.00796 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 15.16 | mm | 0.0606 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.99 | mm | 0.00796 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 24.48 | mm | 0.0979 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.99 | mm | 0.0122 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
