# Zoom lens, 10 elements, 9.225 to 17.55 mm, f/3.6 to 4.59

- lens: US8786956B2/example-5
- source: US8786956B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.225 to 17.55
- f_number: 3.6 to 4.59
- half_field_deg: 49.54 to 31.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Advanced Layers, Inc. from the patent "Zoom lens system, imaging
optical device, and digital appliance". It has 10 elements and 3 aspheric surfaces. The focal length
is 9.225 to 17.55 mm at f/3.6 to 4.59, with a half field of 49.54 to 31.64 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 9.225 | 3.6 | 49.536 | 18.899 | 1.6 | 3.5 | 2.001437 |
| 2 | 12.728 | 3.991 | 40.355 | 9.079 | 3.94 | 6.172 | 2.002186 |
| 3 | 17.55 | 4.586 | 31.643 | 2.31 | 6.44 | 10.858 | 2.00427 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 216.715 | 2.6 | 1.8086 / 40.41 | element 1, asphere |
| 2 | 20.136 | 7.623 | air | asphere |
| 3 | -37.237 | 1.447 | 1.6968 / 55.48 | element 2 |
| 4 | 13.12 | 3.785 | air |  |
| 5 | 23.177 | 5.99 | 1.90366 / 31.31 | element 3 |
| 6 | 270.876 | d6 | air |  |
| 7 | infinity | 4.043 | air | stop |
| 8 | 13.034 | 3.998 | 1.51823 / 58.96 | element 4 |
| 9 | -51.553 | 4.691 | air |  |
| 10 | -15.489 | 1.4 | 1.91082 / 35.25 | element 5 |
| 11 | -103.074 | 0.3 | air |  |
| 12 | 12.464 | 0.7 | 1.83481 / 42.72 | element 6 |
| 13 | 8.887 | 4.768 | 1.497 / 81.61 | element 7 |
| 14 | -18.089 | 0.3 | air |  |
| 15 | 112.624 | 1.5 | 1.58313 / 59.38 | element 8, asphere |
| 16 | infinity | d16 | air |  |
| 17 | 108.106 | 0.8 | 1.83481 / 42.72 | element 9 |
| 18 | 20.891 | d18 | air |  |
| 19 | 40.627 | 3.541 | 1.497 / 81.61 | element 10 |
| 20 | -53.205 | 12 | air |  |
| 21 | infinity | 3 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.7827E-05 | -3.96739E-07 | 1.0401E-09 | -2.44027E-12 | 4.51134E-15 | -4.80714E-18 |
| 2 | 0 | 8.00729E-05 | 7.40588E-08 | -2.99427E-09 | -6.22485E-12 | 1.34619E-14 | 1.07821E-16 |
| 15 | 0 | -1.94917E-04 | -5.69038E-07 | 4.41353E-09 | -5.11978E-10 | 9.10268E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.225 | mm | 0.0369 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.536 deg, position 1 | 9.634 | mm | 0.193 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 12.728 | mm | 0.0509 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 17.55 | mm | 0.0702 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
