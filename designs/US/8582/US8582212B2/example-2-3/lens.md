# Zoom lens, 12 elements, 14.296 to 41.145 mm, f/3.57 to 6.04

- lens: US8582212B2/example-2-3
- source: US8582212B2
- example: Example 2-3, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.296 to 41.145
- f_number: 3.57 to 6.04
- half_field_deg: 39.67 to 14.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging apparatus incorporating
the same". It has 12 elements and 5 aspheric surfaces. The focal length is 14.296 to 41.145 mm at
f/3.57 to 6.04, with a half field of 39.67 to 14.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 14.296 | 3.57 | 39.67 | 29.347 | 2.335 | 5.628 | 11.891 |
| 2 | 24.207 | 4.59 | 24.485 | 15.018 | 3.48 | 20.215 | 10.388 |
| 3 | 41.145 | 6.04 | 14.64 | 1 | 12.69 | 23.83 | 11.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 309.077 | 1.85 | 1.7725 / 49.6 | element 1 |
| 2 | 21.837 | 2.584 | air |  |
| 3 | 42.35 | 2 | 1.58313 / 59.38 | element 2 |
| 4 | 13.369 | 8.468 | air | asphere |
| 5 | 30.605 | 2.5 | 1.84666 / 23.78 | element 3 |
| 6 | 68.19 | d6 | air |  |
| 7 | 42.054 | 7.83 | 1.883 / 40.76 | element 4 |
| 8 | -102.912 | 1.6 | air |  |
| 9 | infinity | 0.9 | air | stop |
| 10 | 15.08 | 4 | 1.497 / 81.54 | element 5, asphere |
| 11 | -31.434 | 1 | 1.91082 / 35.25 | element 6 |
| 12 | 29.998 | 0.776 | air |  |
| 13 | 28.025 | 1 | 1.5927 / 35.31 | element 7 |
| 14 | 12.35 | 0.422 | air |  |
| 15 | 9.844 | 4 | 1.51742 / 52.43 | element 8 |
| 16 | 12.489 | 0.719 | air |  |
| 17 | 15.003 | 5.404 | 1.497 / 81.54 | element 9, asphere |
| 18 | -87.323 | d18 | air | asphere |
| 19 | 210.946 | 1 | 1.834 / 37.16 | element 10 |
| 20 | 19.812 | 0.8 | 1.63387 / 23.38 | element 11 |
| 21 | 36.318 | d21 | air | asphere |
| 22 | -303.237 | 2.898 | 1.7859 / 44.2 | element 12 |
| 23 | -37.288 | d23 | air |  |
| 24 | infinity | 4 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.3907 | -2.802E-05 | -7.7372E-08 | -1.2952E-10 | -1.7021E-13 |
| 10 | -0.2056 | 3.6941E-05 | -1.6821E-07 | 1.5142E-08 | -1.0878E-10 |
| 17 | -2.5969 | 3.5444E-05 | -7.3076E-07 | -3.4696E-08 | 5.598E-11 |
| 18 | 9.5853 | 1.0126E-04 | 6.378E-07 | -3.3217E-08 | 5.4691E-10 |
| 21 | 0 | 1.5275E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.296 | mm | 0.0572 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.33 | mm | 0.0613 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.67 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 24.207 | mm | 0.0968 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.825 | mm | 0.0553 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 41.145 | mm | 0.165 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.021 | mm | 0.0601 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
