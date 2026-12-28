# Zoom lens, 11 elements, 4.5 to 21.6 mm, f/2.08 to 5.2

- lens: US12265206B2/example-5
- source: US12265206B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 21.6
- f_number: 2.08 to 5.2
- half_field_deg: 50.6 to 8.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
11 elements and 3 aspheric surfaces. The focal length is 4.5 to 21.6 mm at f/2.08 to 5.2, with a
half field of 50.6 to 8.48 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d19 |
|---|---|---|---|---|---|
| 1 | 4.5 | 2.08 | 50.6 | 13.41 | 0.4 |
| 2 | 13.05 | 3.64 | 14.2 | 2.6 | 8.63 |
| 3 | 21.6 | 5.2 | 8.48 | 0.35 | 16.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -701.401 | 1.2 | 2.0509 / 26.9 | element 1 |
| 2 | -76.233 | 0.6 | 1.58313 / 59.4 | element 2 |
| 3 | 13.85 | 1.8 | air | asphere |
| 4 | infinity | 0.7 | 1.6968 / 55.5 | element 3 |
| 5 | 29.466 | 1.68 | air |  |
| 6 | -16.719 | 0.45 | 1.6516 / 58.5 | element 4 |
| 7 | 11.132 | 1.87 | 2.0509 / 26.9 | element 5 |
| 8 | 49.984 | d8 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 9.3 | 1.7 | 1.6935 / 53.2 | element 6, asphere |
| 11 | 21.612 | 0.15 | air | asphere |
| 12 | 7.398 | 3.37 | 1.497 / 81.5 | element 7 |
| 13 | -8.308 | 0.15 | air |  |
| 14 | 67.261 | 0.45 | 1.89286 / 20.4 | element 8 |
| 15 | 7.601 | 1.05 | air |  |
| 16 | 8.027 | 3.37 | 1.738 / 32.3 | element 9 |
| 17 | -165.697 | 1.03 | air |  |
| 18 | -4.433 | 0.45 | 1.60311 / 60.6 | element 10 |
| 19 | -16.535 | d19 | air |  |
| 20 | 26.723 | 1.16 | 1.90366 / 31.3 | element 11 |
| 21 | -54.872 | 0.9 | air |  |
| 22 | infinity | 0.5 | 1.52 / 61.4 |  |
| 23 | infinity | 2.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.47374E-04 | 1.22538E-06 | 1.34899E-08 | 1.33362E-09 |
| 10 | 0 | -5.04208E-04 | -2.50613E-05 | -1.39196E-06 | 4.35507E-10 |
| 11 | 0 | 7.93148E-05 | -1.26384E-05 | -1.89698E-06 | 7.97661E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.12 | mm | 0.00848 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 50.6 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 13.05 | mm | 0.0522 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.12 | mm | 0.00848 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 21.6 | mm | 0.0864 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.12 | mm | 0.0108 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
