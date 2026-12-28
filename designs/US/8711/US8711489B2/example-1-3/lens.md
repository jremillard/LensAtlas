# Zoom lens, 10 elements, 12.242 to 48.955 mm, f/3.57 to 6.43

- lens: US8711489B2/example-1-3
- source: US8711489B2
- example: Numerical Example 1-3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.242 to 48.955
- f_number: 3.57 to 6.43
- half_field_deg: 44.89 to 12.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 10 elements and 6 aspheric
surfaces. The focal length is 12.242 to 48.955 mm at f/3.57 to 6.43, with a half field of 44.89 to
12.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 12.242 | 3.57 | 44.89 | 5.5737 | 31.0492 | 2 | 10.2852 |
| 2 | 24.488 | 4.79 | 23.965 | 6.8731 | 13.9977 | 4.8188 | 23.2185 |
| 3 | 48.955 | 6.43 | 12.235 | 5.6229 | 1.5 | 17.3305 | 24.4548 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.278 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 15.8293 | 6.79 | air |  |
| 3 | 57.6 | 1.5 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 14.2261 | 5.19 | air | asphere |
| 5 | 26.3919 | 4.36 | 1.84666 / 23.78 | element 3 |
| 6 | 7000 | d6 | air |  |
| 7 | -31.1517 | 0.8 | 1.804 / 46.57 | element 4 |
| 8 | -2000 | d8 | air |  |
| 9 | 15.5216 | 3.77 | 1.6935 / 53.21 | element 5, asphere |
| 10 | -50.1195 | 1.5 | air | asphere |
| 11 | infinity | 1 | air | stop |
| 12 | 39.2759 | 2.67 | 1.48749 / 70.23 | element 6 |
| 13 | 270.4115 | 0.8 | 1.90366 / 31.32 | element 7 |
| 14 | 10.0543 | 3.86 | 1.48749 / 70.23 | element 8 |
| 15 | -21.2114 | d15 | air |  |
| 16 | -492.9354 | 1 | 1.6935 / 53.21 | element 9, asphere |
| 17 | 20.7531 | d17 | air | asphere |
| 18 | -86.4143 | 3.7 | 1.92286 / 18.9 | element 10 |
| 19 | -32.09 | 10.7674 | air |  |
| 20 | infinity | 4.08 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.337E-06 | 2.0165E-08 | -1.0212E-09 | 5.4041E-12 | -8.9913E-15 |
| 4 | -1.4987 | 1.9557E-05 | 2.3806E-08 | -2.9483E-09 | 1.8044E-11 | -3.8073E-14 |
| 9 | -0.3907 | -6.9351E-06 | -5.4996E-08 | 1.7195E-09 | 0 | 0 |
| 10 | -1.7574 | 4.1334E-05 | -1.3416E-07 | 1.899E-09 | 0 | 0 |
| 16 | 202.728 | 1.7522E-04 | -1.6346E-05 | 9.6613E-07 | -2.8814E-08 | 3.2583E-10 |
| 17 | 3.6836 | 1.5822E-04 | -1.705E-05 | 9.1924E-07 | -2.5812E-08 | 2.7439E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.242 | mm | 0.049 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.2 | mm | 0.0568 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.89 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 24.488 | mm | 0.098 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.2 | mm | 0.0568 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 48.955 | mm | 0.196 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.2 | mm | 0.0568 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
