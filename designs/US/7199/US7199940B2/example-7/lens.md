# Zoom lens, 16 elements, 7.3 to 74 mm, f/2.9 to 5.8

- lens: US7199940B2/example-7
- source: US7199940B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.3 to 74
- f_number: 2.9 to 5.8
- half_field_deg: 38.3 to 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and 2
aspheric surfaces. The focal length is 7.3 to 74 mm at f/2.9 to 5.8, with a half field of 38.3 to
4.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d24 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.3 | 2.9 | 38.3 | 2.2 | 27.4585 | 6.3397 | 5.5885 | 2.2607 | 1.000014 |
| 2 | 32 | 4.4 | 9.65 | 22.0532 | 6.9401 | 1.5162 | 18.4195 | 7.5 | 1.000187 |
| 3 | 74 | 5.8 | 4.15 | 30.5865 | 2.4 | 1.3 | 34.5624 | 4.3401 | 1.000347 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.6356 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 43.7716 | 7.1 | 1.788 / 47.38 | element 2 |
| 3 | 747.0564 | 0.1 | air |  |
| 4 | 38.7003 | 4.3 | 1.497 / 81.61 | element 3 |
| 5 | 157.8453 | d5 | air |  |
| 6 | -18910.916 | 2.2 | 1.77377 / 47.18 | element 4 |
| 7 | 9.0966 | 6.1 | air | asphere |
| 8 | -25.106 | 0.9 | 1.7725 / 49.61 | element 5 |
| 9 | 14.6234 | 2.5 | 1.7552 / 27.51 | element 6 |
| 10 | 42.2604 | 0.1 | air |  |
| 11 | 25.5677 | 2.9 | 1.84666 / 23.78 | element 7 |
| 12 | -321.7062 | d12 | air |  |
| 13 | 41.3021 | 0.9 | 1.85026 / 32.35 | element 8 |
| 14 | 21.8613 | 2.55 | 1.497 / 81.61 | element 9 |
| 15 | -27.2167 | 1.2 | air |  |
| 16 | infinity | 1.2 | air | stop |
| 17 | 12.2623 | 3.7 | 1.60738 / 56.82 | element 10 |
| 18 | -14.9954 | 0.9 | 1.7432 / 49.32 | element 11 |
| 19 | 19.6395 | d19 | air |  |
| 20 | 22.6189 | 3.5 | 1.60602 / 57.44 | element 12, asphere |
| 21 | -18.2518 | 0.6 | air |  |
| 22 | 28.7503 | 2.9 | 1.48749 / 70.24 | element 13 |
| 23 | -26.2714 | 1 | 1.8044 / 39.59 | element 14 |
| 24 | 12.57 | d24 | air |  |
| 25 | 18.6304 | 3.4 | 1.755 / 52.32 | element 15 |
| 26 | -181.4509 | 0.9 | 1.84666 / 23.78 | element 16 |
| 27 | 66.472 | d27 | air |  |
| 28 | infinity | 1.72 | 1.5168 / 64.2 |  |
| 29 | infinity | 1.441 | air |  |
| 30 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.1 | -2.0162E-05 | -4.4138E-07 | 5.9139E-09 | -1.1983E-10 |
| 20 | 0 | -1.1033E-04 | -3.305E-07 | 6.1431E-09 | -1.0856E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 32 | mm | 0.128 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 74 | mm | 0.296 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
