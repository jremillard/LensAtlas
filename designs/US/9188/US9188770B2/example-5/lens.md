# Zoom lens, 11 elements, 6.07 to 63.12 mm, f/2.83 to 2.8

- lens: US9188770B2/example-5
- source: US9188770B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.07 to 63.12
- f_number: 2.83 to 2.8
- half_field_deg: 38.81 to 4.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 5 aspheric surfaces. The focal length is 6.07 to 63.12 mm at
f/2.83 to 2.8, with a half field of 38.81 to 4.04 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.07 | 2.83 | 38.815 | 1.14 | 21.95 | 2.23 | 3.43 | 6.15 |
| 2 | 19.53 | 2.87 | 13.01 | 13.75 | 8.33 | 8.06 | 4.89 | 3.65 |
| 3 | 63.12 | 2.8 | 4.04 | 25.87 | 1.62 | 8.27 | 8.42 | 1.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.309 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 30.655 | 4.41 | 1.497 / 81.54 | element 2 |
| 3 | -315.262 | 0.18 | air |  |
| 4 | 25.604 | 2.96 | 1.497 / 81.54 | element 3 |
| 5 | 63.431 | d5 | air |  |
| 6 | 204.249 | 0.4 | 1.883 / 40.76 | element 4 |
| 7 | 9.295 | 3.07 | air |  |
| 8 | -13.077 | 0.4 | 1.7725 / 49.6 | element 5 |
| 9 | 32.863 | 0.35 | air |  |
| 10 | 23.126 | 1.21 | 2.103 / 18.05 | element 6, asphere |
| 11 | -218.634 | d11 | air |  |
| 12 | infinity | 0.66 | air | stop |
| 13 | 10.479 | 2.95 | 1.76802 / 49.24 | element 7, asphere |
| 14 | -44.326 | 1.37 | air | asphere |
| 15 | 42.445 | 0.4 | 1.84666 / 23.78 | element 8 |
| 16 | 9.322 | 0.84 | air |  |
| 17 | 15.027 | 3.64 | 1.497 / 81.54 | element 9 |
| 18 | -12.418 | d18 | air |  |
| 19 | 47.678 | 0.4 | 1.53071 / 55.6 | element 10 |
| 20 | 9.948 | d20 | air | asphere |
| 21 | 39.823 | 2.18 | 1.53071 / 55.6 | element 11 |
| 22 | -19.956 | d22 | air | asphere |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -1.43277E-05 | -2.93628E-07 | 0 |
| 13 | 0 | -8.11392E-05 | 4.69104E-07 | 0 |
| 14 | 0 | 1.73834E-04 | 0 | 0 |
| 20 | 0 | 9.08553E-05 | 0 | 0 |
| 22 | 0 | 6.54949E-05 | -3.14591E-06 | 4.77055E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.07 | mm | 0.0243 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 19.53 | mm | 0.0781 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 63.12 | mm | 0.252 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
