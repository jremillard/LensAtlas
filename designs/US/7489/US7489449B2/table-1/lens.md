# Zoom lens, 11 elements, 16.76 to 26.72 mm, f/2.2 to 2.81

- lens: US7489449B2/table-1
- source: US7489449B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.76 to 26.72
- f_number: 2.2 to 2.81
- half_field_deg: 33.6 to 22.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens for projection and projection display
device". It has 11 elements and 2 aspheric surfaces. The focal length is 16.76 to 26.72 mm at f/2.2
to 2.81, with a half field of 33.6 to 22.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d12 | d14 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.76 | 2.2 | 33.6 | 20.08 | 22.29 | 1.31 | 33.5 | 0.536799 |
| 2 | 21.17 | 2.48 | 27.6 | 9.77 | 23.11 | 2.2 | 39.18 | 0.434204 |
| 3 | 26.72 | 2.81 | 22.4 | 2.25 | 22.23 | 3.53 | 45.56 | 0.287768 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.768 | 5.75 | 1.5168 / 64.2 | element 1 |
| 2 | 279.923 | 0.5 | air |  |
| 3 | 37.258 | 1.6 | 1.72916 / 54.7 | element 2 |
| 4 | 20.522 | 5.38 | air |  |
| 5 | 86.667 | 1.4 | 1.834 / 37.2 | element 3 |
| 6 | 23.161 | 3.96 | air |  |
| 7 | 192.598 | 3.76 | 1.84666 / 23.8 | element 4 |
| 8 | -55.214 | 0.2 | air |  |
| 9 | -54.758 | 1.3 | 1.6779 / 55.3 | element 5 |
| 10 | 40.714 | d10 | air |  |
| 11 | 46.269 | 3.64 | 1.60562 / 43.7 | element 6 |
| 12 | -161.878 | d12 | air |  |
| 13 | 24.141 | 4.16 | 1.6779 / 50.7 | element 7 |
| 14 | -57.971 | d14 | air |  |
| 15 | 263.912 | 1.5 | 1.68893 / 31.1 | element 8, asphere |
| 16 | 18.486 | 2.94 | air | asphere |
| 17 | -24.482 | 1.2 | 1.80518 / 25.4 | element 9 |
| 18 | 1368.571 | 0.15 | air |  |
| 19 | 1886.868 | 3.19 | 1.56384 / 60.7 | element 10 |
| 20 | -30.448 | 0.33 | air |  |
| 21 | 209.015 | 5.18 | 1.6393 / 44.9 | element 11 |
| 22 | -20.541 | d22 | air |  |
| 23 | infinity | 3 | 1.48749 / 70.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 15 | -1 | -1.0471568E-04 | -4.3620137E-05 | -3.5084393E-06 | -8.9583417E-08 | 7.611776E-09 | 1.2664597E-09 | 1.2929374E-10 |
| 16 | -1 | -7.5836214E-05 | 5.1552071E-06 | -2.6776992E-06 | 8.4726801E-09 | 1.2869468E-08 | 1.0715066E-09 | -1.224544E-11 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 15 | 1.0846301E-11 | 5.0629956E-13 | -6.358624E-14 | -2.1857224E-14 | -3.3387951E-15 | -2.5030973E-16 | -1.7200227E-17 |
| 16 | -1.4783182E-11 | -2.2041223E-12 | -1.3456856E-13 | 1.7775463E-14 | 6.7404111E-15 | 4.9499512E-16 | -1.0245881E-16 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 15 | 8.8322444E-18 | 2.0826063E-21 | 2.4986267E-37 | 3.9921875E-38 |
| 16 | -9.0115329E-19 | -8.7157272E-33 | -7.3577881E-38 | -1.0839844E-38 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.76 | mm | 0.067 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 21.17 | mm | 0.0847 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 26.72 | mm | 0.107 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
