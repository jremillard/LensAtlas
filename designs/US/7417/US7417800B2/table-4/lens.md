# Zoom lens, 9 elements, 6.28 to 16.6 mm, f/2.9 to 5.7

- lens: US7417800B2/table-4
- source: US7417800B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.28 to 16.6
- f_number: 2.9 to 5.7
- half_field_deg: 31 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 9 elements and 5 aspheric
surfaces. The focal length is 6.28 to 16.6 mm at f/2.9 to 5.7, with a half field of 31 to 12.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.28 | 2.9 | 31 | 11.81 | 3 | 1.49 | 2.56 | 0.60603 |
| 2 | 10.2 | 4.1 | 19.7 | 6.66 | 6.78 | 4.43 | 1 | 0.61076 |
| 3 | 16.6 | 5.7 | 12.1 | 0.7 | 3.53 | 13.04 | 1.6 | 0.61844 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.80610 / 40.9 | element 1 |
| 2 | 7.397 | 2.02 | air | asphere |
| 3 | infinity | 6.8 | 1.84666 / 23.8 | prism, filter or cover glass |
| 4 | infinity | 0.28 | air |  |
| 5 | 17.009 | 0.6 | 1.72916 / 54.7 | element 2 |
| 6 | 10.544 | 1.5 | 1.84666 / 23.8 | element 3 |
| 7 | 25.079 | d7 | air |  |
| 8 | 7.878 | 1.96 | 1.58636 / 60.9 | element 4, asphere |
| 9 | -50.342 | 0.1 | air | asphere |
| 10 | 5.339 | 2.01 | 1.48749 / 70.2 | element 5 |
| 11 | 6.999 | 0.6 | 1.80518 / 25.4 | element 6 |
| 12 | 3.188 | 0.2 | air |  |
| 13 | 3.356 | 1.5 | 1.51701 / 57.6 | element 7 |
| 14 | 4.266 | d14 | air |  |
| 15 | 10.278 | 1.42 | 1.51633 / 64.1 | element 8 |
| 16 | 17.278 | d16 | air |  |
| 17 | -90.000 | 2.8 | 1.54358 / 55.7 | element 9, asphere |
| 18 | -9.135 | d18 | air | asphere |
| 19 | infinity | 0.5 | 1.51633 / 64.1 | prism, filter or cover glass |
| 20 | infinity | 0.51 | air |  |
| 21 | infinity | 0.3 | 1.51633 / 64.1 | prism, filter or cover glass |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -2.0233E-04 | -4.1636E-06 | -1.9175E-08 |
| 8 | 0 | -3.3178E-05 | 5.2309E-07 | 0 |
| 9 | 0 | 2.3195E-04 | 0 | 0 |
| 17 | 0 | -6.584E-04 | 0 | 0 |
| 18 | 0 | -1.3214E-04 | 5.4923E-06 | -5.0595E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.28 | mm | 0.0251 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.2 | mm | 0.0408 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 16.6 | mm | 0.0664 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The text gives the place of the stop: 1.00 mm behind the 14th surface.
