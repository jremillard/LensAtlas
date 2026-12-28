# Zoom lens, 8 elements, 5.81 to 23.19 mm, f/2.86 to 3.5

- lens: US7471453B2/embodiment-3
- source: US7471453B2
- example: Embodiment 3, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.81 to 23.19
- f_number: 2.86 to 3.5
- half_field_deg: 33.58 to 8.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 5.81 to 23.19 mm at f/2.86 to 3.5,
with a half field of 33.58 to 8.62 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d10 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.81 | 2.86 | 33.58 | 0.7 | 20 | 7.142 | 0.998 | 1.104693 |
| 2 | 11.61 | 3.01 | 16.83 | 10.04 | 9.212 | 7.29 | 2.299 | 1.066799 |
| 3 | 23.19 | 3.5 | 8.62 | 15.843 | 0.3 | 10.899 | 1.79 | 1.115361 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.433 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 13.068 | 4.195 | air |  |
| 3 | infinity | 12 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 30.525 | 3.323 | 1.72916 / 54.7 | element 2 |
| 6 | -28.97 | d6 | air |  |
| 7 | -17.932 | 0.8 | 1.66547 / 55.2 | element 3, asphere |
| 8 | 7.149 | 0.792 | air | asphere |
| 9 | 8.668 | 2.3 | 1.84666 / 23.8 | element 4 |
| 10 | 17.616 | d10 | air |  |
| 11 | infinity | 1.9 | air | stop |
| 12 | 7.079 | 1.8 | 1.72916 / 54.7 | element 5 |
| 13 | 770.451 | 1.619 | air |  |
| 14 | 9.327 | 1.9 | 1.66547 / 55.2 | element 6, asphere |
| 15 | -28.836 | 0.7 | 1.84666 / 23.8 | element 7 |
| 16 | 5.49 | d16 | air |  |
| 17 | 8.399 | 2.15 | 1.8047 / 41 | element 8, asphere |
| 18 | 18.335 | d18 | air |  |
| 19 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 2.35E-04 | -1.65E-06 | -2.82E-08 | 3.95E-10 |
| 8 | 0 | 9.38E-05 | -1.74E-06 | 9.24E-09 | -4E-09 |
| 14 | 0 | -7.14E-04 | 8.27E-07 | -6.21E-06 | 4.36E-07 |
| 17 | 0 | -3.47E-05 | 1.77E-06 | 2.34E-08 | 2.22E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.81 | mm | 0.0232 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.61 | mm | 0.0464 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 23.19 | mm | 0.0928 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
