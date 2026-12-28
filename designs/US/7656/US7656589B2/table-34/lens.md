# Zoom lens, 12 elements, 4.78 to 45.22 mm, f/3.37 to 4.94

- lens: US7656589B2/table-34
- source: US7656589B2
- example: Table 34, TABLE-US-00034 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.78 to 45.22
- f_number: 3.37 to 4.94
- half_field_deg: 38.41 to 4.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 4 aspheric surfaces. The focal length is 4.78 to 45.22 mm at f/3.37 to 4.94,
with a half field of 38.41 to 4.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.78 | 3.37 | 38.41 | 0.6 | 16.003 | 3.177 | 4.313 | 0.933057 |
| 2 | 14.73 | 4.92 | 13.51 | 7.693 | 4.983 | 9.271 | 9.471 | 0.937117 |
| 3 | 45.22 | 4.94 | 4.47 | 20.326 | 1.15 | 12.094 | 6.349 | 0.930308 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.924 | 0.9 | 1.84666 / 23.8 | element 1 |
| 2 | 27.049 | 3.3 | 1.497 / 81.6 | element 2 |
| 3 | -164.464 | 0.15 | air |  |
| 4 | 21.389 | 2.341 | 1.72916 / 54.7 | element 3 |
| 5 | 49.394 | d5 | air |  |
| 6 | 163.907 | 1 | 1.8047 / 41 | element 4, asphere |
| 7 | 4.838 | 3.23 | air | asphere |
| 8 | -10.207 | 0.6 | 1.6968 / 55.5 | element 5 |
| 9 | 138.636 | 0.282 | air |  |
| 10 | 21.331 | 1.43 | 1.92286 / 20.9 | element 6 |
| 11 | -34.11 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 4.948 | 2.027 | 1.48749 / 70.4 | element 7 |
| 14 | 324.565 | 1.638 | air |  |
| 15 | 13.243 | 1.343 | 1.80359 / 40.8 | element 8, asphere |
| 16 | -97.629 | 0.6 | 1.84666 / 23.8 | element 9 |
| 17 | 7.718 | d17 | air |  |
| 18 | 15.068 | 1.9 | 1.48749 / 70.4 | element 10 |
| 19 | -16.695 | 0.67 | 1.84666 / 23.8 | element 11 |
| 20 | -25.409 | d20 | air |  |
| 21 | -532.456 | 0.94 | 1.51443 / 63.3 | element 12 |
| 22 | -24.259 | 1.188 | air | asphere |
| 23 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.94E-05 | -5.88E-07 | -7.06E-09 | 3.19E-10 |
| 7 | 0 | -3.61E-04 | -2.16E-05 | 1.21E-06 | -9.26E-08 |
| 15 | 0 | -1.31E-03 | -3E-05 | -9.17E-06 | 6.26E-07 |
| 22 | 0 | 9.57E-04 | -1.04E-04 | 6.34E-06 | -1.55E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.78 | mm | 0.0191 | printed | TABLE-US-00034 or the text next to it |
| f_2 | focal length | position 2 | 14.73 | mm | 0.0589 | printed | TABLE-US-00034 or the text next to it |
| f_3 | focal length | position 3 | 45.22 | mm | 0.181 | printed | TABLE-US-00034 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants, stop.
