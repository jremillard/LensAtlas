# Zoom lens, 13 elements, 5.6 to 55.94 mm, f/2.9 to 4.04

- lens: US7426085B2/embodiment-6
- source: US7426085B2
- example: Embodiment 6, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 55.94
- f_number: 2.9 to 4.04
- half_field_deg: 29.74 to 3.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Lens barrel, imaging device
and camera". It has 13 elements and 3 aspheric surfaces. The focal length is 5.6 to 55.94 mm at
f/2.9 to 4.04, with a half field of 29.74 to 3.27 degrees. The table gives 3 positions.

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
| 1 | 5.6 | 2.9 | 29.74 | 0.6 | 21.053 | 6.441 | 10.605 | 1.086034 |
| 2 | 17.78 | 3.84 | 10.2 | 10.692 | 8.984 | 8.524 | 20.591 | 1.076789 |
| 3 | 55.94 | 4.04 | 3.27 | 19.499 | 2.1 | 13.872 | 22.126 | 1.100681 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.063 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 24.652 | 4.6 | 1.497 / 81.61 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 26.244 | 2.9 | 1.7725 / 49.65 | element 3 |
| 5 | 77.733 | d5 | air |  |
| 6 | 77.733 | 0.65 | 1.834 / 37.35 | element 4 |
| 7 | 6.477 | 2.861 | air |  |
| 8 | infinity | 9 | 1.62299 / 58.11 |  |
| 9 | infinity | 0.65 | air |  |
| 10 | -25.209 | 1.1 | 1.60602 / 57.44 | element 5, asphere |
| 11 | 25.41 | 0.6 | air |  |
| 12 | 65.498 | 2 | 1.84666 / 23.78 | element 6 |
| 13 | -15.314 | 0.6 | 1.72916 / 54.66 | element 7 |
| 14 | -117.149 | d14 | air |  |
| 15 | infinity | 1.8 | air | stop |
| 16 | 11.411 | 2 | 1.74993 / 45.37 | element 8, asphere |
| 17 | 5567.666 | 3.17 | air |  |
| 18 | 8.561 | 1.8 | 1.6516 / 58.44 | element 9 |
| 19 | 51.156 | 0.6 | 1.84666 / 23.78 | element 10 |
| 20 | 6.246 | d20 | air |  |
| 21 | 9.563 | 2 | 1.5145 / 63.05 | element 11, asphere |
| 22 | 20.711 | d22 | air |  |
| 23 | 13.588 | 2.15 | 1.6968 / 55.48 | element 12 |
| 24 | -13.588 | 0.6 | 1.84666 / 23.78 | element 13 |
| 25 | -40.372 | 0.5 | air |  |
| 26 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 2.05463E-04 | 1.42715E-06 | -7.30631E-08 | 5.54472E-09 |
| 16 | 0 | -6.02689E-05 | 2.80713E-08 | -9.04056E-09 | 0 |
| 21 | 0 | -1.1331E-04 | -4.35396E-07 | 3.74061E-08 | -1.3227E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.78 | mm | 0.0711 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 55.94 | mm | 0.224 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
