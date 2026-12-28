# Zoom lens, 11 elements, 4.751 to 82.62 mm, f/2.92 to 4.26

- lens: US8432618B2/embodiment-1
- source: US8432618B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.751 to 82.62
- f_number: 2.92 to 4.26
- half_field_deg: 38.57 to 2.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 4 aspheric surfaces. The focal length is 4.751 to 82.62 mm at f/2.92 to 4.26,
with a half field of 38.57 to 2.47 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.751 | 2.92486 | 38.5676 | 0.6 | 27.7961 | 5.4844 | 6.5511 | 0.895826 |
| 2 | 30.0025 | 3.57246 | 6.8579 | 23.5768 | 5.1165 | 6.8655 | 12.7118 | 0.869748 |
| 3 | 82.6202 | 4.25648 | 2.4697 | 31.3391 | 2.1 | 18.4089 | 4.6022 | 0.843172 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.95131 | 1.15 | 1.84666 / 23.8 | element 1 |
| 2 | 35.22252 | 5.331 | 1.497 / 81.6 | element 2 |
| 3 | -329.0392 | 0.15 | air |  |
| 4 | 30.25473 | 3.4 | 1.72916 / 54.7 | element 3 |
| 5 | 74.29786 | d5 | air |  |
| 6 | 86.76676 | 1.4 | 1.8047 / 41 | element 4, asphere |
| 7 | 7.17138 | 4.153 | air | asphere |
| 8 | -28.12858 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 14.932 | 0.8017 | air |  |
| 10 | 15.09606 | 2.1 | 1.92286 / 20.9 | element 6 |
| 11 | 448.3589 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 6.83784 | 2 | 1.497 / 81.6 | element 7 |
| 14 | 92.77361 | 2.6 | air |  |
| 15 | 12.04701 | 1.7 | 1.74993 / 45.4 | element 8, asphere |
| 16 | -11.68449 | 0.45 | 1.8061 / 33.3 | element 9 |
| 17 | 8.69889 | d17 | air |  |
| 18 | 15.03761 | 2.9 | 1.60602 / 57.4 | element 10, asphere |
| 19 | -11.34538 | 0.55 | 1.68893 / 31.2 | element 11 |
| 20 | -43.3535 | d20 | air |  |
| 21 | infinity | 0.9 | 1.51633 / 64 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.19861E-07 | 1.19643E-06 | -1.99492E-08 | 9.22946E-11 |
| 7 | 0 | -2.80307E-05 | -2.5061E-06 | 2.50202E-07 | -5.28542E-09 |
| 15 | 0 | -4.71331E-04 | -5.18201E-06 | -8.11898E-07 | 1.27773E-08 |
| 18 | 0 | -1.57275E-05 | 1.25521E-06 | -1.76417E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.751 | mm | 0.019 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89591 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5676 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 30.0025 | mm | 0.12 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87002 | mm | 0.015 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 82.6202 | mm | 0.33 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.84415 | mm | 0.0413 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
