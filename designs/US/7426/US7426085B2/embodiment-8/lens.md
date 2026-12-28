# Zoom lens, 12 elements, 5.6 to 55.87 mm, f/2.89 to 4.2

- lens: US7426085B2/embodiment-8
- source: US7426085B2
- example: Embodiment 8, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 55.87
- f_number: 2.89 to 4.2
- half_field_deg: 29.74 to 3.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Lens barrel, imaging device
and camera". It has 12 elements and 3 aspheric surfaces. The focal length is 5.6 to 55.87 mm at
f/2.89 to 4.2, with a half field of 29.74 to 3.28 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.6 | 2.89 | 29.74 | 0.6 | 22.958 | 6.87 | 9.243 | 1.091207 |
| 2 | 17.78 | 3.94 | 10.2 | 10.177 | 9.039 | 11.57 | 18.463 | 1.077287 |
| 3 | 55.87 | 4.2 | 3.28 | 19.495 | 2.1 | 21.064 | 15.907 | 1.114021 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.649 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 24.155 | 4.6 | 1.497 / 81.61 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 27.312 | 2.9 | 1.7725 / 49.65 | element 3 |
| 5 | 84.456 | d5 | air |  |
| 6 | 84.456 | 0.65 | 1.834 / 37.35 | element 4 |
| 7 | 5.848 | 2.608 | air |  |
| 8 | infinity | 9 | 1.62299 / 58.11 |  |
| 9 | infinity | 0.324 | air |  |
| 10 | -21.301 | 0.72 | 1.66547 / 55.18 | element 5, asphere |
| 11 | 17.419 | 0.485 | air |  |
| 12 | 36.744 | 2 | 1.84666 / 23.78 | element 6 |
| 13 | -23.72 | d13 | air |  |
| 14 | infinity | 1.8 | air | stop |
| 15 | 11.496 | 2 | 1.74993 / 45.37 | element 7, asphere |
| 16 | -73.174 | 3.262 | air |  |
| 17 | 11.831 | 1.8 | 1.6516 / 58.44 | element 8 |
| 18 | -26.925 | 0.6 | 1.80518 / 25.46 | element 9 |
| 19 | 7.009 | d19 | air |  |
| 20 | 11.933 | 1.8 | 1.5145 / 63.05 | element 10, asphere |
| 21 | 31.454 | d21 | air |  |
| 22 | 13.241 | 2.15 | 1.6968 / 55.48 | element 11 |
| 23 | -13.241 | 0.6 | 1.7552 / 27.52 | element 12 |
| 24 | -40.391 | 0.5 | air |  |
| 25 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 2.94613E-04 | 3.42754E-06 | -1.36154E-07 | 7.20999E-09 |
| 15 | 0 | -7.97329E-05 | 6.33797E-08 | -1.42916E-08 | 1.27635E-10 |
| 20 | 0 | -5.27869E-05 | 8.63176E-08 | 1.15686E-09 | -2.44882E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 17.78 | mm | 0.0711 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 55.87 | mm | 0.223 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
