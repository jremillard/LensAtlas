# Zoom lens, 8 elements, 14.24 to 41.18 mm, f/3.6 to 5.8

- lens: US9465204B2/example-1
- source: US9465204B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.24 to 41.18
- f_number: 3.6 to 5.8
- half_field_deg: 41.2 to 14.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 7 aspheric surfaces. The focal length is 14.24 to 41.18 mm at f/3.6 to
5.8, with a half field of 41.2 to 14.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 14.24 | 3.596 | 41.2 | 18.7 | 2.031 | 7.849 |
| 2 | 24.25 | 4.418 | 24.7 | 7.466 | 5.615 | 11.465 |
| 3 | 41.18 | 5.802 | 14.95 | 0.5 | 11.656 | 15.372 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.501 | 0.8 | 1.7725 / 49.6 | element 1 |
| 2 | 11.209 | 4.041 | air |  |
| 3 | -45.096 | 0.7 | 1.497 / 81.54 | element 2 |
| 4 | 23.551 | 0.289 | air |  |
| 5 | 16.607 | 1.82 | 2.001 / 29.13 | element 3 |
| 6 | 30.33 | d6 | air |  |
| 7 | 10.861 | 2.248 | 1.80139 / 45.45 | element 4, asphere |
| 8 | 234.877 | 0.539 | air | asphere |
| 9 | infinity | 1.1 | air | stop |
| 10 | 903.915 | 0.4 | 1.6668 / 33.05 | element 5 |
| 11 | 7.093 | 3.523 | 1.497 / 81.54 | element 6 |
| 12 | -19 | d12 | air | asphere |
| 13 | -36.032 | 0.6 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 19.12 | d14 | air | asphere |
| 15 | 681.183 | 4.279 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -19.776 | 14.218 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 5.7968E-05 | 5.3399E-07 | 4.2448E-08 | 3.5914E-10 | 1.8404E-12 |
| 8 | 0 | 1.7402E-04 | -1.2118E-06 | 1.1537E-07 | -8.4375E-10 | -2.0822E-11 |
| 12 | 0 | 6.3514E-05 | 8.6302E-06 | -4.8301E-07 | 1.7306E-08 | -2.6091E-11 |
| 13 | 0 | 1.3252E-03 | -3.5798E-05 | -6.7078E-07 | 4.214E-08 | 1.1014E-10 |
| 14 | 0 | 1.415E-03 | -3.2179E-05 | -7.7489E-07 | 4.2602E-08 | -2.5783E-11 |
| 15 | 0 | -7.3221E-05 | 1.8445E-06 | -8.7997E-09 | -2.8574E-11 | 2.2692E-13 |
| 16 | 0 | -4.0767E-05 | 5.4018E-08 | 1.9184E-08 | -2.0974E-10 | 6.4768E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.24 | mm | 0.057 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.218 | mm | 0.0569 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.2 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.25 | mm | 0.097 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.218 | mm | 0.0569 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 41.18 | mm | 0.165 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.218 | mm | 0.0569 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
