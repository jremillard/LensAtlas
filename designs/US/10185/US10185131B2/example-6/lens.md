# Zoom lens, 11 elements, 14.28 to 41.23 mm, f/3.78 to 6.2

- lens: US10185131B2/example-6
- source: US10185131B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 41.23
- f_number: 3.78 to 6.2
- half_field_deg: 41.67 to 15.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 11 elements and 4 aspheric surfaces. The focal length is 14.28 to
41.23 mm at f/3.78 to 6.2, with a half field of 41.67 to 15.07 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d21 |
|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.78 | 41.675 | 16.39 | 4.11 | 1.85 |
| 2 | 24.26 | 4.91 | 25.045 | 6.59 | 4.03 | 8.18 |
| 3 | 41.23 | 6.2 | 15.07 | 0.7 | 4.12 | 18.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.397 | 0.9 | 1.83481 / 42.71 | element 1 |
| 2 | 11.944 | 5.12 | air |  |
| 3 | -33.318 | 0.8 | 1.816 / 46.62 | element 2 |
| 4 | -104.401 | 0.3 | air |  |
| 5 | 22.063 | 1.84 | 1.92286 / 18.9 | element 3 |
| 6 | 40 | d6 | air |  |
| 7 | 11.402 | 3.12 | 1.6935 / 53.21 | element 4, asphere |
| 8 | -71.319 | 1 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | 16.989 | 1.61 | 1.56732 / 42.82 | element 5 |
| 11 | -25.938 | 1 | 1.84666 / 23.78 | element 6 |
| 12 | 11.99 | 0.72 | air |  |
| 13 | 27.742 | 1 | 1.883 / 40.76 | element 7 |
| 14 | 10.876 | 2.04 | 1.57501 / 41.5 | element 8 |
| 15 | -14.549 | d15 | air |  |
| 16 | -28.917 | 2.32 | 1.63493 / 23.9 | element 9, asphere |
| 17 | -15 | 2 | air |  |
| 18 | -8.044 | 0.8 | 1.53071 / 55.69 | element 10 |
| 19 | -20.001 | 0.85 | air |  |
| 20 | -13.068 | 1 | 1.53071 / 55.69 | element 11 |
| 21 | -29.347 | d21 | air | asphere |
| 22 | infinity | 4 | 1.51633 / 64.14 |  |
| 23 | infinity | 2.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | -1.171 | 3.90034E-05 | 2.47055E-07 |
| 8 | 0 | 5.76059E-05 | 0 |
| 16 | 0 | 5.40447E-05 | -2.66457E-07 |
| 21 | 0 | -2.61663E-05 | -2.68337E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.675 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 24.26 | mm | 0.097 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 41.23 | mm | 0.165 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
