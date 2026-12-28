# Zoom lens, 10 elements, 6.2 to 52.01 mm, f/2.86 to 5.92

- lens: US8154806B2/embodiment-2
- source: US8154806B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.2 to 52.01
- f_number: 2.86 to 5.92
- half_field_deg: 29.93 to 3.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 10 elements and 4 aspheric surfaces. The focal length is 6.2 to 52.01 mm at f/2.86 to
5.92, with a half field of 29.93 to 3.92 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d11 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.2 | 2.86 | 29.935 | 0.6 | 3.42 | 18.45 | 5.81 | 5.58 | 0.14268 |
| 2 | 11.87 | 4.24 | 16.74 | 3.57 | 4.77 | 8.99 | 15.13 | 4.37 | 0.145637 |
| 3 | 52.01 | 5.92 | 3.925 | 19.47 | 0.9 | 1.07 | 27.82 | 3.47 | 0.100447 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.406 | 0.1 | 1.62524 / 25.2 | element 1, asphere |
| 2 | 19.497 | 4.26 | 1.8352 / 53 | element 2 |
| 3 | 109.277 | d3 | air |  |
| 4 | 44.993 | 0.95 | 1.8275 / 51.5 | element 3 |
| 5 | 8.74 | 4 | air |  |
| 6 | infinity | 11.5 | 2.0033 / 28.3 |  |
| 7 | infinity | d7 | air |  |
| 8 | -25.448 | 1.35 | 1.56732 / 42.8 | element 4, asphere |
| 9 | 13.094 | 0.41 | air |  |
| 10 | 16.345 | 1.48 | 1.92286 / 18.9 | element 5 |
| 11 | 61.229 | d11 | air |  |
| 12 | infinity | 0.65 | air | stop |
| 13 | 10.883 | 2.09 | 1.48749 / 70.2 | element 6, asphere |
| 14 | -31.344 | 0.1 | air |  |
| 15 | 6.228 | 3.17 | 1.48749 / 70.2 | element 7 |
| 16 | 11.707 | 0.6 | 2.0033 / 28.3 | element 8 |
| 17 | 5.148 | 2.35 | air |  |
| 18 | 9.889 | 1.26 | 1.48749 / 70.2 | element 9 |
| 19 | 54.982 | d19 | air |  |
| 20 | 29.723 | 2.08 | 1.48749 / 70.2 | element 10, asphere |
| 21 | -23.965 | d21 | air |  |
| 22 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.9 | air |  |
| 24 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.00147318 | -2.76172E-06 | 1.65539E-08 | -2.04516E-10 | 7.68381E-13 |
| 8 | -6.65199 | 5.51647E-05 | 3.24022E-06 | -1.86697E-07 | 3.36903E-09 |
| 13 | 1.49601 | -2.91442E-04 | -2.01215E-06 | -7.61092E-08 | 1.12157E-09 |
| 20 | -23.0773 | -2.61671E-05 | 4.44146E-06 | 6.0986E-08 | -6.83702E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11.87 | mm | 0.0475 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 52.01 | mm | 0.208 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
