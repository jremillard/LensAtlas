# Zoom lens, 12 elements, 5.72 to 54.91 mm, f/2.88 to 4.23

- lens: US7307797B2/embodiment-6
- source: US7307797B2
- example: Embodiment 6, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.72 to 54.91
- f_number: 2.88 to 4.23
- half_field_deg: 30.96 to 3.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, lens
barrel, imaging device and camera". It has 12 elements and 3 aspheric surfaces. The focal length is
5.72 to 54.91 mm at f/2.88 to 4.23, with a half field of 30.96 to 3.39 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.72 | 2.88 | 30.96 | 1.907 | 20.3013 | 6.9473 | 8.7132 | 1.088386 |
| 2 | 17.78 | 3.97 | 10.35 | 11.0972 | 7.3686 | 10.535 | 18.0582 | 1.049923 |
| 3 | 54.91 | 4.23 | 3.39 | 20.8191 | 1.5 | 20.0138 | 14.4466 | 1.092712 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.235 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 26.81 | 4.7 | 1.497 / 81.61 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 26.098 | 3.1 | 1.7725 / 49.65 | element 3 |
| 5 | 85.264 | d5 | air |  |
| 6 | 85.264 | 0.65 | 1.83481 / 42.72 | element 4 |
| 7 | 6.2 | 3.504 | air |  |
| 8 | infinity | 4.5 | 1.62299 / 58.17 |  |
| 9 | infinity | 4.5 | 1.62299 / 58.17 |  |
| 10 | infinity | 0.524 | air |  |
| 11 | -14.854 | 0.72 | 1.66547 / 55.18 | element 5, asphere |
| 12 | 27.893 | 0.297 | air |  |
| 13 | 138.643 | 2 | 1.84666 / 23.78 | element 6 |
| 14 | -18.386 | d14 | air |  |
| 15 | infinity | 1.8 | air | stop |
| 16 | 10.312 | 2 | 1.8061 / 40.73 | element 7 |
| 17 | 243.603 | 2.472 | air |  |
| 18 | 11.465 | 2 | 1.66547 / 55.18 | element 8, asphere |
| 19 | -15.089 | 0.6 | 1.80518 / 25.46 | element 9 |
| 20 | 7.416 | d20 | air |  |
| 21 | 11.951 | 1.7 | 1.51443 / 63.28 | element 10, asphere |
| 22 | 27.633 | d22 | air |  |
| 23 | 13.7 | 2.3 | 1.6968 / 55.48 | element 11 |
| 24 | -13.7 | 0.6 | 1.7552 / 27.52 | element 12 |
| 25 | -30.837 | 0.5 | air |  |
| 26 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -2.5004 | 1.3852E-04 | 1.9875E-06 | -3.6336E-08 | 1.9112E-09 |
| 18 | 0 | -2.0999E-04 | -1.7665E-06 | -1.4733E-07 | 3.11E-09 |
| 21 | -0.27652 | -3.4717E-05 | 7.8066E-07 | -3.0819E-08 | 5.2779E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.72 | mm | 0.0229 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.78 | mm | 0.0711 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 54.91 | mm | 0.22 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
