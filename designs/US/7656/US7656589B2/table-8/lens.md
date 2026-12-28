# Zoom lens, 11 elements, 4.77 to 45.12 mm, f/3.4 to 5.05

- lens: US7656589B2/table-8
- source: US7656589B2
- example: Table 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.77 to 45.12
- f_number: 3.4 to 5.05
- half_field_deg: 38.45 to 4.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 4 aspheric surfaces. The focal length is 4.77 to 45.12 mm at f/3.4 to 5.05,
with a half field of 38.45 to 4.49 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.77 | 3.4 | 38.45 | 0.6 | 15.236 | 3.111 | 4.669 | 0.903978 |
| 2 | 14.72 | 4.79 | 13.5 | 8.439 | 4.659 | 5.844 | 10.132 | 0.907397 |
| 3 | 45.12 | 5.05 | 4.49 | 20.353 | 1.15 | 11.997 | 5.951 | 0.906993 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.08 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 27.817 | 3.3 | 1.497 / 81.6 | element 2 |
| 3 | -169.179 | 0.15 | air |  |
| 4 | 21.775 | 2.3 | 1.72916 / 54.7 | element 3 |
| 5 | 50.927 | d5 | air |  |
| 6 | 110.873 | 1 | 1.8047 / 41 | element 4, asphere |
| 7 | 4.809 | 3.13 | air | asphere |
| 8 | -13.542 | 0.6 | 1.6968 / 55.5 | element 5 |
| 9 | 30.31 | 0.282 | air |  |
| 10 | 15.194 | 1.43 | 1.92286 / 20.9 | element 6 |
| 11 | -76.264 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 4.535 | 1.63 | 1.48749 / 70.4 | element 7 |
| 14 | 90.653 | 1.693 | air |  |
| 15 | 12.214 | 1.5 | 1.80359 / 40.8 | element 8, asphere |
| 16 | -30.559 | 0.6 | 1.84666 / 23.8 | element 9 |
| 17 | 6.998 | d17 | air |  |
| 18 | 13.311 | 1.5 | 1.48749 / 70.4 | element 10 |
| 19 | -68.265 | d19 | air |  |
| 20 | 19.3 | 1 | 1.51443 / 63.3 | element 11, asphere |
| 21 | 97.2 | 0.688 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.9E-05 | -1.03E-06 | -1.96E-08 | 7.01E-10 |
| 7 | 0 | -3.34E-04 | -1.61E-05 | 6.73E-07 | -9.15E-08 |
| 15 | 0 | -1.64E-03 | -5.24E-05 | -1.12E-05 | 4.9E-07 |
| 20 | 0 | -7.5E-04 | 1E-04 | -6E-06 | 1.45E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.77 | mm | 0.0191 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 14.72 | mm | 0.0589 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 45.12 | mm | 0.18 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants, stop.
