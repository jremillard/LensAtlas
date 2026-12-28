# Zoom lens, 9 elements, 5.83 to 23.19 mm, f/2.82 to 3.84

- lens: US7471453B2/embodiment-4
- source: US7471453B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.83 to 23.19
- f_number: 2.82 to 3.84
- half_field_deg: 32.89 to 8.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 4 aspheric surfaces. The focal length is 5.83 to 23.19 mm at f/2.82 to 3.84,
with a half field of 32.89 to 8.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.83 | 2.82 | 32.89 | 0.8 | 23.001 | 4.47 | 3.139 | 1.086626 |
| 2 | 11.6 | 3.14 | 17.38 | 10.802 | 10.791 | 6.016 | 3.795 | 1.082559 |
| 3 | 23.19 | 3.84 | 8.77 | 16.304 | 0.3 | 10.702 | 4.109 | 1.094786 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.796 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 22.088 | 6.895 | air |  |
| 3 | infinity | 19 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 23.158 | 3.891 | 1.72916 / 54.7 | element 2 |
| 6 | 286.387 | d6 | air |  |
| 7 | 21.533 | 1 | 1.8061 / 33.3 | element 3 |
| 8 | 8.481 | 4.626 | air |  |
| 9 | -24.301 | 0.8 | 1.66547 / 55.2 | element 4, asphere |
| 10 | 14.139 | 0.792 | air | asphere |
| 11 | 16.605 | 2.3 | 1.84666 / 23.8 | element 5 |
| 12 | -188.578 | d12 | air |  |
| 13 | infinity | 1.9 | air | stop |
| 14 | 8.227 | 1.8 | 1.72916 / 54.7 | element 6 |
| 15 | 596.126 | 1.619 | air |  |
| 16 | 8.336 | 1.9 | 1.66547 / 55.2 | element 7, asphere |
| 17 | -89.535 | 0.7 | 1.84666 / 23.8 | element 8 |
| 18 | 5.717 | d18 | air |  |
| 19 | 10.386 | 2.15 | 1.8047 / 41 | element 9, asphere |
| 20 | 20.893 | d20 | air |  |
| 21 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -2.36E-04 | 9.1E-06 | -1.16E-07 | 3.13E-10 |
| 10 | 0 | -2.45E-04 | 9.51E-06 | -1.11E-07 | 1.95E-11 |
| 16 | 0 | -3.68E-04 | -7.08E-06 | -8.59E-07 | 3.71E-08 |
| 19 | 0 | -7.4E-05 | 1.7E-06 | -6.65E-08 | 1.54E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.83 | mm | 0.0233 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 23.19 | mm | 0.0928 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
