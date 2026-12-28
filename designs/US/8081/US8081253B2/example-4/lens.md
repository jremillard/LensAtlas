# Zoom lens, 6 elements, 4.75 to 16.63 mm, f/2.96 to 6.16

- lens: US8081253B2/example-4
- source: US8081253B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 16.63
- f_number: 2.96 to 6.16
- half_field_deg: 39.08 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 7 aspheric surfaces. The focal length is 4.75 to 16.63 mm at
f/2.96 to 6.16, with a half field of 39.08 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.75 | 2.96 | 39.08 | 12.6 | 2.3 | 3.24 |
| 2 | 7.51 | 3.72 | 25.855 | 7.11 | 5.41 | 2.8 |
| 3 | 16.63 | 6.16 | 12 | 1.6 | 14.09 | 2.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.267 | 0.75 | 1.8061 / 40.92 | element 1, asphere |
| 2 | 6.106 | 1.88 | air | asphere |
| 3 | 8.717 | 1.35 | 1.92286 / 18.9 | element 2 |
| 4 | 16 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 3.893 | 1.77 | 1.55606 / 64.53 | element 3, asphere |
| 7 | -21.375 | 0.1 | air | asphere |
| 8 | 6.044 | 1.5 | 2.10225 / 16.8 | element 4 |
| 9 | 3.352 | d9 | air | asphere |
| 10 | -10 | 0.8 | 1.52542 / 55.78 | element 5, asphere |
| 11 | -12.572 | 0.1 | air |  |
| 12 | -34.726 | 1.57 | 1.52542 / 55.78 | element 6 |
| 13 | -7.254 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.5387E-04 | -1.82491E-05 | 9.03444E-09 | 2.97648E-09 |
| 2 | 0.48 | 4.91521E-04 | -3.93247E-06 | -7.5024E-07 | -4.68586E-08 |
| 6 | -1.448 | 1.68446E-03 | 5.28303E-06 | -1.50101E-05 | 1.409E-06 |
| 7 | 0 | -7.336E-04 | 1.2172E-05 | 1.45238E-06 | 0 |
| 9 | 0 | 3.00679E-03 | 3.47555E-04 | 0 | 0 |
| 10 | 0 | -3.3353E-04 | 5.44978E-05 | 0 | 0 |
| 13 | -0.522 | 8.89558E-05 | 3.35121E-05 | 2.97775E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.08 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 7.51 | mm | 0.03 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 16.63 | mm | 0.0665 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
