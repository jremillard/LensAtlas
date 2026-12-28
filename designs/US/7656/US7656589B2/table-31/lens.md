# Zoom lens, 11 elements, 4.77 to 45.02 mm, f/3.41 to 5.05

- lens: US7656589B2/table-31
- source: US7656589B2
- example: Table 31, TABLE-US-00031 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.77 to 45.02
- f_number: 3.41 to 5.05
- half_field_deg: 38.46 to 4.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 4 aspheric surfaces. The focal length is 4.77 to 45.02 mm at f/3.41 to 5.05,
with a half field of 38.46 to 4.49 degrees. The table gives 3 positions.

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
| 1 | 4.77 | 3.41 | 38.46 | 0.6 | 15.149 | 4.378 | 2.958 | 0.938306 |
| 2 | 14.72 | 4.71 | 13.51 | 9.823 | 5.664 | 8.086 | 5.95 | 0.958648 |
| 3 | 45.02 | 5.05 | 4.49 | 20.367 | 1.27 | 12.653 | 2.249 | 0.9471 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.491 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 27.059 | 3.3 | 1.497 / 81.6 | element 2 |
| 3 | -155.201 | 0.15 | air |  |
| 4 | 21.333 | 2.3 | 1.72916 / 54.7 | element 3 |
| 5 | 48.081 | d5 | air |  |
| 6 | 123.112 | 1 | 1.8047 / 41 | element 4, asphere |
| 7 | 4.796 | 3.12 | air | asphere |
| 8 | -12.815 | 0.6 | 1.6968 / 55.5 | element 5 |
| 9 | 37.957 | 0.2 | air |  |
| 10 | 16.049 | 1.43 | 1.92286 / 20.9 | element 6 |
| 11 | -59.796 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 4.472 | 1.889 | 1.48749 / 70.4 | element 7 |
| 14 | 573.182 | 1.375 | air |  |
| 15 | 9.937 | 1.535 | 1.80359 / 40.8 | element 8, asphere |
| 16 | -35.719 | 0.6 | 1.84666 / 23.8 | element 9 |
| 17 | 5.995 | d17 | air |  |
| 18 | 10.604 | 1.4 | 1.48749 / 70.4 | element 10 |
| 19 | 52.097 | d19 | air |  |
| 20 | 19.586 | 0.9 | 1.51443 / 63.3 | element 11, asphere |
| 21 | 97.2 | 0.6 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.35E-04 | -3.04E-06 | -5.65E-08 | 1.43E-09 |
| 7 | 0 | -2.01E-04 | -1.56E-05 | 1.48E-06 | -1.52E-07 |
| 15 | 0 | -1.72E-03 | -5.53E-05 | -1.68E-05 | 1.03E-06 |
| 20 | 0 | -3.57E-04 | 4.63E-05 | -2.81E-06 | 9.04E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.77 | mm | 0.0191 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 14.72 | mm | 0.0589 | printed | TABLE-US-00031 or the text next to it |
| f_3 | focal length | position 3 | 45.02 | mm | 0.18 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants, stop.
