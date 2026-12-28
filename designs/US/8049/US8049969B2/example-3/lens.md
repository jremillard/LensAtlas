# Zoom lens, 9 elements, 4.52 to 23.6 mm, f/2.9 to 6

- lens: US8049969B2/example-3
- source: US8049969B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.52 to 23.6
- f_number: 2.9 to 6
- half_field_deg: 45.85 to 9.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 9 elements and 8 aspheric surfaces. The focal length is 4.52 to 23.6 mm at
f/2.9 to 6, with a half field of 45.85 to 9.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.52 | 2.9 | 45.85 | 24.51 | 1.45 | 2.1 | 1.73 |
| 2 | 11.53 | 4.28 | 18.715 | 6.73 | 2.71 | 6.97 | 4.08 |
| 3 | 23.6 | 6 | 9.255 | 1.83 | 10.02 | 13.76 | 3.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -58.252 | 0.69 | 1.76802 / 49.24 | element 1, asphere |
| 2 | 7.349 | 3.1 | air | asphere |
| 3 | 9.916 | 2 | 2.00179 / 19.31 | element 2, asphere |
| 4 | 13.854 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 9.029 | 1.8 | 1.51633 / 64.14 | element 3, asphere |
| 7 | -93.008 | 0.05 | air | asphere |
| 8 | 30 | 2.17 | 1.497 / 81.54 | element 4 |
| 9 | -16.435 | 0.05 | air |  |
| 10 | 9.171 | 2.29 | 1.85135 / 40.1 | element 5 |
| 11 | -73.87 | 0.5 | 2.0033 / 28.27 | element 6 |
| 12 | 5.453 | 1.1 | air |  |
| 13 | 70.957 | 1.3 | 1.497 / 81.54 | element 7 |
| 14 | -25.063 | d14 | air |  |
| 15 | -14.958 | 0.74 | 1.497 / 81.54 | element 8 |
| 16 | -31.945 | d16 | air |  |
| 17 | 13.56 | 2.78 | 1.77377 / 47.17 | element 9, asphere |
| 18 | 112.969 | d18 | air | asphere |
| 19 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.49792E-04 | -6E-06 | 1.95148E-08 | 0 |
| 2 | 0 | 4.83437E-05 | 1.20289E-05 | 6.18006E-08 | -7.30695E-09 |
| 3 | 0 | -5.0042E-04 | 4.82138E-06 | -1.97022E-08 | 0 |
| 4 | 0 | -4.09429E-04 | 2.54425E-06 | 0 | 0 |
| 6 | 0 | -5.03622E-04 | -9.27314E-06 | -6.04749E-07 | 0 |
| 7 | 0 | -1.37694E-04 | -9.18372E-06 | -5.22518E-07 | 0 |
| 17 | 0 | 2.86793E-04 | 5.56408E-06 | 4.77748E-08 | 1.2574E-09 |
| 18 | 0 | 4.3E-04 | 7E-06 | 2E-07 | 1E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.52 | mm | 0.0181 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.24 | mm | 0.013 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.85 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 11.53 | mm | 0.0461 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.59 | mm | 0.0224 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 23.6 | mm | 0.0944 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
