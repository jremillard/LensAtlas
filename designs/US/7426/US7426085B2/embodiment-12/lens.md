# Zoom lens, 12 elements, 5.6 to 55.92 mm, f/3.02 to 4.63

- lens: US7426085B2/embodiment-12
- source: US7426085B2
- example: Embodiment 12, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 55.92
- f_number: 3.02 to 4.63
- half_field_deg: 29.76 to 3.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Lens barrel, imaging device
and camera". It has 12 elements and 3 aspheric surfaces. The focal length is 5.6 to 55.92 mm at
f/3.02 to 4.63, with a half field of 29.76 to 3.28 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.6 | 3.02 | 29.76 | 0.6 | 23.928 | 4.482 | 9.787 | 1.090489 |
| 2 | 17.77 | 4.27 | 10.21 | 11.503 | 8.932 | 10.595 | 18.67 | 1.097608 |
| 3 | 55.92 | 4.63 | 3.28 | 24.26 | 1.867 | 15.187 | 21.143 | 1.09412 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.262 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 29.073 | 5 | 1.48749 / 70.45 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 34.129 | 3.45 | 1.7725 / 49.65 | element 3 |
| 5 | 131.374 | d5 | air |  |
| 6 | 131.374 | 0.622 | 1.835 / 42.97 | element 4 |
| 7 | 7.415 | 3.107 | air |  |
| 8 | infinity | 9.955 | 1.60602 / 57.44 | element 5 |
| 9 | 8.982 | 0.889 | air | asphere |
| 10 | 14.445 | 1.956 | 1.84666 / 23.78 | element 6 |
| 11 | 124.554 | d11 | air |  |
| 12 | infinity | 1.6 | air | stop |
| 13 | 11.406 | 2.222 | 1.74993 / 45.37 | element 7, asphere |
| 14 | -179.729 | 2.364 | air |  |
| 15 | 9.109 | 1.778 | 1.6516 / 58.44 | element 8 |
| 16 | 51.305 | 0.622 | 1.84666 / 23.78 | element 9 |
| 17 | 6.386 | d17 | air |  |
| 18 | 12.858 | 2 | 1.48749 / 70.45 | element 10, asphere |
| 19 | 50.758 | d19 | air |  |
| 20 | 18.068 | 2.178 | 1.6968 / 55.48 | element 11 |
| 21 | -18.068 | 0.622 | 1.8061 / 40.73 | element 12 |
| 22 | -86.793 | 0.5 | air |  |
| 23 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -3.17619E-04 | 4.00225E-06 | -3.61249E-07 | 6.75321E-09 |
| 13 | 0 | -6.93182E-05 | 3.5024E-07 | -3.73254E-08 | 5.84032E-10 |
| 18 | 0 | -6.18889E-05 | 3.97368E-07 | 3.14618E-08 | -1.22505E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 17.77 | mm | 0.0711 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 55.92 | mm | 0.224 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
