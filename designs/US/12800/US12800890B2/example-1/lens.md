# Zoom lens, 10 elements, 14.4 to 29.1 mm, f/4.1 to 6.4

- lens: US12800890B2/example-1
- source: US12800890B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 29.1
- f_number: 4.1 to 6.4
- half_field_deg: 43.4 to 25.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus, and image
pickup system". It has 10 elements and 4 aspheric surfaces. The focal length is 14.4 to 29.1 mm at
f/4.1 to 6.4, with a half field of 43.4 to 25.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 14.4 | 4.1 | 43.4 | 16.11 | 1.84 | 10.29 |
| 2 | 20.07 | 5.05 | 31.7 | 8.43 | 1 | 18.81 |
| 3 | 29.1 | 6.4 | 25.1 | 0.74 | 6.15 | 21.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.124 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 12.042 | 4.29 | air |  |
| 3 | 43.105 | 2.5 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 20.966 | 1.99 | air | asphere |
| 5 | 35.204 | 2.9 | 1.77047 / 29.7 | element 3 |
| 6 | -114.527 | 1.97 | air |  |
| 7 | -32.492 | 1 | 1.497 / 81.5 | element 4 |
| 8 | -70.456 | d8 | air |  |
| 9 | 18.171 | 1.94 | 1.7725 / 49.6 | element 5 |
| 10 | -529.066 | 2.48 | air |  |
| 11 | infinity | 1.38 | air | stop |
| 12 | 12.421 | 1.79 | 1.59282 / 68.6 | element 6 |
| 13 | 44.069 | 0.36 | air |  |
| 14 | -46.037 | 1 | 1.68893 / 31.1 | element 7 |
| 15 | 10.684 | 0.48 | air |  |
| 16 | 25.111 | 3.36 | 1.59282 / 68.6 | element 8 |
| 17 | -21.982 | d17 | air |  |
| 18 | -18.435 | 2 | 1.5311 / 55.9 | element 9, asphere |
| 19 | -32.813 | d19 | air | asphere |
| 20 | -120 | 4.59 | 1.63854 / 55.4 | element 10 |
| 21 | -29.908 | 11.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.94309E-05 | 7.11824E-07 | -3.52027E-09 |
| 4 | 0 | -1.48535E-04 | 6.59805E-07 | -5.15433E-09 |
| 18 | 0 | 2.68346E-04 | 2.81044E-06 | -9.40023E-08 |
| 19 | 0 | 2.67097E-04 | 1.59679E-06 | -5.1174E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.78 | mm | 0.0471 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 20.07 | mm | 0.0803 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 11.78 | mm | 0.0471 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 11.78 | mm | 0.0471 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
