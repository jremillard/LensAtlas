# Zoom lens, 12 elements, 4.25 to 40.84 mm, f/3.5 to 5.21

- lens: US7656589B2/table-40
- source: US7656589B2
- example: Table 40, TABLE-US-00040 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.25 to 40.84
- f_number: 3.5 to 5.21
- half_field_deg: 38.39 to 4.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 5 aspheric surfaces. The focal length is 4.25 to 40.84 mm at f/3.5 to 5.21,
with a half field of 38.39 to 4.39 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.25 | 3.5 | 38.39 | 0.7 | 12.82 | 2.666 | 3.42 | 0.885406 |
| 2 | 20.44 | 5.2 | 8.73 | 13.781 | 2.577 | 7.789 | 8.581 | 0.895444 |
| 3 | 40.84 | 5.21 | 4.39 | 20.206 | 0.9 | 11.297 | 4.703 | 0.909209 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.413 | 0.85 | 1.84666 / 23.8 | element 1 |
| 2 | 26.433 | 3.141 | 1.497 / 81.6 | element 2 |
| 3 | -128.561 | 0.15 | air |  |
| 4 | 20.186 | 2.17 | 1.72916 / 54.7 | element 3 |
| 5 | 42.317 | d5 | air |  |
| 6 | 114.594 | 1 | 1.8047 / 41 | element 4 |
| 7 | 4.187 | 2.971 | air | asphere |
| 8 | -11.251 | 0.72 | 1.48749 / 70.4 | element 5 |
| 9 | 20.348 | 1.587 | 1.9982 / 20.6 | element 6 |
| 10 | -45.169 | d10 | air | asphere |
| 11 | infinity | 0.9 | air | stop |
| 12 | 4.607 | 2.012 | 1.497 / 81.6 | element 7 |
| 13 | -80 | 0.999 | air |  |
| 14 | 9.54 | 1.387 | 1.80359 / 40.8 | element 8, asphere |
| 15 | 24.907 | 0.58 | 1.84666 / 23.8 | element 9 |
| 16 | 5.477 | d16 | air |  |
| 17 | 11.648 | 2.2 | 1.48749 / 70.4 | element 10 |
| 18 | -21.54 | 0.6 | 1.84666 / 23.8 | element 11 |
| 19 | -40.812 | d19 | air |  |
| 20 | 18.749 | 1.196 | 1.5168 / 64.2 | element 12, asphere |
| 21 | -67.041 | 0.661 | air | asphere |
| 22 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -4.52E-04 | 1.47E-05 | -1.05E-06 | -8.69E-08 |
| 10 | 0 | -2.24E-04 | -1.12E-05 | 8.16E-07 | -4.57E-08 |
| 14 | 0 | -1.59E-03 | -6.27E-05 | -3.92E-06 | -5.29E-07 |
| 20 | 0 | 4.11E-04 | 1.52E-05 | 3.87E-06 | 0 |
| 21 | 0 | 1.3E-03 | -5.15E-05 | 8.53E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.25 | mm | 0.017 | printed | TABLE-US-00040 or the text next to it |
| f_2 | focal length | position 2 | 20.44 | mm | 0.0818 | printed | TABLE-US-00040 or the text next to it |
| f_3 | focal length | position 3 | 40.84 | mm | 0.163 | printed | TABLE-US-00040 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
