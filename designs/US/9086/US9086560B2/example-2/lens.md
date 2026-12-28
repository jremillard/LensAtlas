# Zoom lens, 15 elements, 15.71 to 23.57 mm, f/2.09 to 2.34

- lens: US9086560B2/example-2
- source: US9086560B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.71 to 23.57
- f_number: 2.09 to 2.34
- half_field_deg: 39.7 to 29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image projection apparatus
including the same". It has 15 elements and 2 aspheric surfaces. The focal length is 15.71 to 23.57
mm at f/2.09 to 2.34, with a half field of 39.7 to 29 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d12 | d15 | d18 | d22 | d28 | d33 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.71 | 2.09 | 39.7 | 41.52 | 1 | 14.56 | 1.2 | 2.88 | 1 | 7.109323 |
| 2 | 19.32 | 2.22 | 34 | 21.29 | 7.07 | 14.99 | 4.66 | 3.33 | 10.83 | 7.016921 |
| 3 | 23.57 | 2.34 | 29 | 5.02 | 9.13 | 14.63 | 9.33 | 2.65 | 21.4 | 6.909053 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 545.489 | 3 | 1.51633 / 64.1 | element 1, asphere |
| 2 | 60.029 | 12.35 | air |  |
| 3 | 156.652 | 3 | 1.7725 / 49.6 | element 2, asphere |
| 4 | 27.556 | 19.19 | air |  |
| 5 | -36.914 | 1.8 | 1.59522 / 67.7 | element 3 |
| 6 | 201.069 | 6.62 | air |  |
| 7 | -266.353 | 2 | 1.92286 / 18.9 | element 4 |
| 8 | 347.12 | 0.3 | air |  |
| 9 | 210.26 | 7.55 | 1.72047 / 34.7 | element 5 |
| 10 | -42.892 | d10 | air |  |
| 11 | 106.207 | 3.49 | 1.48749 / 70.2 | element 6 |
| 12 | -4185.435 | d12 | air |  |
| 13 | 74.561 | 3.97 | 1.76182 / 26.5 | element 7 |
| 14 | 4474.99 | 16.01 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 237.197 | 5.34 | 1.51633 / 64.1 | element 8 |
| 17 | -26.786 | 3.06 | 1.883 / 40.8 | element 9 |
| 18 | -40.11 | d18 | air |  |
| 19 | infinity | 0.69 | air | stop |
| 20 | -75.983 | 1.3 | 1.85026 / 32.3 | element 10 |
| 21 | 23.251 | 6.37 | 1.51633 / 64.1 | element 11 |
| 22 | -37.163 | d22 | air |  |
| 23 | -22.979 | 1.5 | 1.85026 / 32.3 | element 12 |
| 24 | 216.614 | 0.3 | air |  |
| 25 | 140.186 | 5.86 | 1.51633 / 64.1 | element 13 |
| 26 | -31.193 | 1.84 | air |  |
| 27 | -283.515 | 7 | 1.43875 / 94.9 | element 14 |
| 28 | -27.977 | d28 | air |  |
| 29 | 77.314 | 5.3 | 1.80809 / 22.8 | element 15 |
| 30 | -302.74 | 2.75 | air |  |
| 31 | infinity | 37.84 | 1.51633 / 64.1 |  |
| 32 | infinity | 19.5 | 1.80518 / 25.4 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.71589E-06 | -6.26043E-09 | 8.48317E-12 | -8.17005E-15 | 4.99409E-18 | -8.72477E-22 | 1.17602E-24 |
| 3 | 0 | -5.80139E-06 | 4.26527E-09 | 5.1596E-12 | -2.0999E-14 | -5.12328E-19 | 8.95205E-20 | -7.33804E-23 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.66693E-27 | 1.37909E-30 |
| 3 | -1.42487E-25 | 1.71252E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.71 | mm | 0.0628 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 45.76 | mm | 0.183 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.7 deg, position 1 | 13.1 | mm | 0.262 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 19.32 | mm | 0.0773 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 45.76 | mm | 0.183 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 34.0 deg, position 2 | 13.1 | mm | 0.262 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 23.57 | mm | 0.0943 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 45.76 | mm | 0.183 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 29.0 deg, position 3 | 13.1 | mm | 0.262 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, stop.
- **Doubtful value** `bf_2` (calculated 45.5242): printed BF 45.76 is constant over zoom but the
  table's paraxial focus gives 45.52.
- **Doubtful value** `bf_3` (calculated 45.4163): printed BF 45.76 is constant over zoom but the
  table's paraxial focus gives 45.42.
