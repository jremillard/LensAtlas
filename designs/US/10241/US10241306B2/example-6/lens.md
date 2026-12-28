# Telephoto lens, 19 elements, 484.265 mm, f/4.07

- lens: US10241306B2/example-6
- source: US10241306B2
- example: Example 6, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 484.265
- f_number: 4.07
- half_field_deg: 1.25
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Telephoto lens and image pickup apparatus
using the same". It has 19 elements and one aspheric surface. The focal length is 484.265 mm at
f/4.07, with a half field of 1.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.654 | 13 | 1.48749 / 70.23 | element 1 |
| 2 | 725.665 | 47.516 | air |  |
| 3 | 88.3 | 19 | 1.4586 / 90.2 | element 2 |
| 4 | 460 | 0.2 | 1.63493 / 23.9 | element 3 |
| 5 | 425.73 | 25.711 | air | asphere |
| 6 | 159.278 | 3.5 | 1.6968 / 55.53 | element 4 |
| 7 | 52.456 | 16.678 | 1.43875 / 94.66 | element 5 |
| 8 | 642.788 | 1.115 | air |  |
| 9 | 75.639 | 14.502 | 1.43875 / 94.66 | element 6 |
| 10 | -169.631 | 3 | 1.7725 / 49.6 | element 7 |
| 11 | 88.384 | 49.365 | air |  |
| 12 | 126.793 | 7.012 | 1.6668 / 33.05 | element 8 |
| 13 | 1509.702 | 7.032 | air |  |
| 14 | infinity | 19 | air | stop |
| 15 | 272.463 | 2.2 | 1.8081 / 22.76 | element 9 |
| 16 | -188.242 | 0.9 | 1.7725 / 49.6 | element 10 |
| 17 | 35.183 | 25.039 | air |  |
| 18 | 31.52 | 1 | 1.90366 / 31.32 | element 11 |
| 19 | 21.805 | 5.171 | 1.51633 / 64.14 | element 12 |
| 20 | -215.706 | 3.6 | air |  |
| 21 | 208.803 | 3.155 | 1.85478 / 24.8 | element 13 |
| 22 | -41.327 | 0.9 | 1.6968 / 55.53 | element 14 |
| 23 | 23.298 | 4.989 | air |  |
| 24 | -30.877 | 0.9 | 1.6968 / 55.53 | element 15 |
| 25 | 862.133 | 3.3 | air |  |
| 26 | 54.469 | 7.881 | 1.60342 / 38.03 | element 16 |
| 27 | -21.833 | 2.48 | 1.92286 / 20.88 | element 17 |
| 28 | -32.743 | 10.3 | air |  |
| 29 | 53.974 | 5.9 | 1.6668 / 33.05 | element 18 |
| 30 | -60.924 | 2.5 | 1.92286 / 20.88 | element 19 |
| 31 | 691.964 | 17.325379 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | 1E-10 | -5E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 484.265 | mm | 1.94 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.323 | mm | 0.242 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
