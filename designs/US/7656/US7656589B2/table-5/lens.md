# Zoom lens, 11 elements, 4.78 to 45.08 mm, f/3.42 to 5.06

- lens: US7656589B2/table-5
- source: US7656589B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.78 to 45.08
- f_number: 3.42 to 5.06
- half_field_deg: 38.43 to 4.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 4 aspheric surfaces. The focal length is 4.78 to 45.08 mm at f/3.42 to 5.06,
with a half field of 38.43 to 4.48 degrees. The table gives 3 positions.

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
| 1 | 4.78 | 3.42 | 38.43 | 0.6 | 15.152 | 4.348 | 2.969 | 0.944763 |
| 2 | 14.73 | 4.68 | 13.5 | 9.961 | 5.698 | 7.804 | 5.996 | 0.971337 |
| 3 | 45.08 | 5.06 | 4.48 | 20.373 | 1.27 | 12.67 | 2.186 | 0.961303 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.485 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 27.054 | 3.3 | 1.497 / 81.6 | element 2 |
| 3 | -154.962 | 0.15 | air |  |
| 4 | 21.339 | 2.3 | 1.72916 / 54.7 | element 3 |
| 5 | 48.072 | d5 | air |  |
| 6 | 123.201 | 1 | 1.8047 / 41 | element 4, asphere |
| 7 | 4.796 | 3.12 | air | asphere |
| 8 | -12.82 | 0.6 | 1.6968 / 55.5 | element 5 |
| 9 | 37.938 | 0.2 | air |  |
| 10 | 16.039 | 1.43 | 1.92286 / 20.9 | element 6 |
| 11 | -59.796 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 4.472 | 1.891 | 1.48749 / 70.4 | element 7 |
| 14 | 580.442 | 1.376 | air |  |
| 15 | 9.932 | 1.535 | 1.80359 / 40.8 | element 8, asphere |
| 16 | -35.991 | 0.6 | 1.84666 / 23.8 | element 9 |
| 17 | 5.997 | d17 | air |  |
| 18 | 10.643 | 1.4 | 1.48749 / 70.4 | element 10 |
| 19 | 49.419 | d19 | air |  |
| 20 | 19.327 | 0.9 | 1.51443 / 63.3 | element 11, asphere |
| 21 | 97.2 | 0.6 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.35E-04 | -3.04E-06 | -5.65E-08 | 1.43E-09 |
| 7 | 0 | -1.99E-04 | -1.57E-05 | 1.49E-06 | -1.52E-07 |
| 15 | 0 | -1.72E-03 | -5.5E-05 | -1.67E-05 | 1.01E-06 |
| 20 | 0 | -3.54E-04 | 4.64E-05 | -2.8E-06 | 9.02E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.78 | mm | 0.0191 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 14.73 | mm | 0.0589 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 45.08 | mm | 0.18 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants, stop.
