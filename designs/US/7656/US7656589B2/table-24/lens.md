# Zoom lens, 12 elements, 4.78 to 45.18 mm, f/3.44 to 4.92

- lens: US7656589B2/table-24
- source: US7656589B2
- example: Table 24, TABLE-US-00024 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.78 to 45.18
- f_number: 3.44 to 4.92
- half_field_deg: 38.42 to 4.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 4 aspheric surfaces. The focal length is 4.78 to 45.18 mm at f/3.44 to 4.92,
with a half field of 38.42 to 4.47 degrees. The table gives 3 positions.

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
| 1 | 4.78 | 3.44 | 38.42 | 0.65 | 15.893 | 4.335 | 3.289 | 0.909566 |
| 2 | 14.72 | 4.83 | 13.5 | 8.144 | 4.673 | 8.685 | 8.897 | 0.919299 |
| 3 | 45.18 | 4.92 | 4.47 | 20.363 | 1.15 | 12.257 | 5.385 | 0.917304 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.739 | 0.9 | 1.84666 / 23.8 | element 1 |
| 2 | 26.938 | 3.3 | 1.497 / 81.6 | element 2 |
| 3 | -162.75 | 0.15 | air |  |
| 4 | 21.217 | 2.487 | 1.72916 / 54.7 | element 3 |
| 5 | 48.287 | d5 | air |  |
| 6 | 169.698 | 1 | 1.8047 / 41 | element 4, asphere |
| 7 | 4.837 | 3.4 | air | asphere |
| 8 | -9.955 | 0.7 | 1.6968 / 55.5 | element 5 |
| 9 | 159.199 | 0.282 | air |  |
| 10 | 22.962 | 1.5 | 1.92286 / 20.9 | element 6 |
| 11 | -33.053 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 4.96 | 1.963 | 1.48749 / 70.4 | element 7 |
| 14 | 628.529 | 1.684 | air |  |
| 15 | 13.124 | 1.325 | 1.80359 / 40.8 | element 8, asphere |
| 16 | -104.389 | 0.6 | 1.84666 / 23.8 | element 9 |
| 17 | 7.829 | d17 | air |  |
| 18 | 14.496 | 2.4 | 1.48749 / 70.4 | element 10 |
| 19 | -15.887 | 0.67 | 1.84666 / 23.8 | element 11 |
| 20 | -25.725 | d20 | air |  |
| 21 | -60.551 | 0.924 | 1.51443 / 63.3 | element 12 |
| 22 | -18.498 | 1.188 | air | asphere |
| 23 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.9E-05 | -5.46E-07 | -6.32E-09 | 2.94E-10 |
| 7 | 0 | -3.63E-04 | -2.27E-05 | 1.26E-06 | -9.26E-08 |
| 15 | 0 | -1.3E-03 | -3.51E-05 | -8.43E-06 | 5.96E-07 |
| 22 | 0 | 9.93E-04 | -1.04E-04 | 6.47E-06 | -1.61E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.78 | mm | 0.0191 | printed | TABLE-US-00024 or the text next to it |
| f_2 | focal length | position 2 | 14.72 | mm | 0.0589 | printed | TABLE-US-00024 or the text next to it |
| f_3 | focal length | position 3 | 45.18 | mm | 0.181 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants, stop.
