# Zoom lens, 10 elements, 5.14 to 48.77 mm, f/3.34 to 5.94

- lens: US7692872B2/example-8
- source: US7692872B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.14 to 48.77
- f_number: 3.34 to 5.94
- half_field_deg: 39.7 to 4.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 10 elements and 8 aspheric surfaces. The focal length is 5.14 to 48.77 mm at
f/3.34 to 5.94, with a half field of 39.7 to 4.52 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.14 | 3.34 | 39.7 | 0.2 | 16.01 | 3.81 | 3.65 |
| 2 | 8.83 | 4.22 | 23.475 | 3.68 | 11.71 | 8.26 | 3.35 |
| 3 | 15.86 | 5.04 | 13.43 | 8.61 | 8.09 | 12.21 | 3.62 |
| 4 | 28.04 | 5.74 | 7.775 | 13.19 | 5.18 | 15.58 | 3.49 |
| 5 | 48.77 | 5.94 | 4.52 | 16.98 | 1.13 | 16.47 | 3.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.439 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 17.417 | 3.62 | 1.7725 / 49.6 | element 2 |
| 3 | -175.427 | d3 | air | asphere |
| 4 | -298.762 | 0.6 | 1.83215 / 52.64 | element 3, asphere |
| 5 | 5.81 | 0.18 | 1.63494 / 23.22 | element 4 |
| 6 | 6.908 | 2.77 | air | asphere |
| 7 | -52.263 | 1.36 | 2.10225 / 16.79 | element 5 |
| 8 | -20.087 | 0.7 | 1.83481 / 42.71 | element 6 |
| 9 | -439.754 | d9 | air | asphere |
| 10 | infinity | 0.3 | air | stop |
| 11 | 5.672 | 2.38 | 1.6935 / 53.21 | element 7, asphere |
| 12 | -19.883 | 0.1 | air | asphere |
| 13 | 5.524 | 1.46 | 1.497 / 81.54 | element 8 |
| 14 | 28.65 | 0.7 | 2.0033 / 28.27 | element 9 |
| 15 | 3.573 | d15 | air |  |
| 16 | 22.853 | 2.63 | 1.76802 / 49.24 | element 10, asphere |
| 17 | -19.395 | d17 | air | asphere |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.40596E-06 | 2.90241E-09 | -1.31621E-10 | 5.56532E-13 |
| 4 | 9.661 | 6.64183E-05 | -1.72799E-07 | -3.0765E-08 | 2.41368E-10 |
| 6 | 0.487 | 1.64831E-04 | 1.00413E-05 | 2.05487E-07 | -1.14355E-08 |
| 9 | -2.956 | -3.23248E-04 | -5.07611E-06 | 2.2998E-07 | -1.0995E-08 |
| 11 | 0.983 | -1.14283E-03 | -3.98324E-05 | -1.29308E-06 | -7.14395E-08 |
| 12 | -9.537 | 3.2731E-04 | -5.55283E-06 | 2.95069E-07 | 1.14587E-07 |
| 16 | 0 | 6.07309E-05 | -1.51566E-06 | 0 | 0 |
| 17 | 0 | 8.53815E-05 | -4.11223E-06 | 4.70838E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.7 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 8.83 | mm | 0.0353 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.475 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.84 | mm | 0.0194 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 15.86 | mm | 0.0634 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.43 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.11 | mm | 0.0204 | printed | TABLE-US-00008 or the text next to it |
| f_4 | focal length | position 4 | 28.04 | mm | 0.112 | printed | TABLE-US-00008 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.775 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.98 | mm | 0.0199 | printed | TABLE-US-00008 or the text next to it |
| f_5 | focal length | position 5 | 48.77 | mm | 0.195 | printed | TABLE-US-00008 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.52 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.94 | mm | 0.0244 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful values** `bf_2` (calculated 4.81564), `bf_3` (calculated 5.07306), `bf_4` (calculated
  4.9353), `bf_5` (calculated 4.88414): printed BF equals the table spaces with plates in air (total
  lens length adds up); the paraxial focus of the rounded data differs slightly.
