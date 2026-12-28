# Zoom lens, 6 elements, 5.18 to 19.88 mm, f/2.96 to 6.7

- lens: US8879162B2/example-4
- source: US8879162B2
- example: Example 4, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.18 to 19.88
- f_number: 2.96 to 6.7
- half_field_deg: 41.21 to 10.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 7 aspheric surfaces. The focal length is 5.18 to 19.88 mm at
f/2.96 to 6.7, with a half field of 41.21 to 10.79 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.18 | 2.96 | 41.21 | 10.62 | 2.37 | 3.97 |
| 2 | 9.88 | 4.19 | 21.21 | 4.27 | 7.99 | 3.47 |
| 3 | 19.88 | 6.7 | 10.79 | 0.5 | 18.38 | 3.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.515 | 0.7 | 1.53071 / 55.69 | element 1, asphere |
| 2 | 4.849 | 1 | air | asphere |
| 3 | 6.696 | 1.8 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 14 | d4 | air | asphere |
| 5 | infinity | 0.74 | air | stop |
| 6 | 4.371 | 1.38 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -11.511 | 0.1 | air | asphere |
| 8 | 7.711 | 1.25 | 1.58313 / 59.38 | element 4 |
| 9 | -11.568 | 0.4 | 1.64769 / 33.79 | element 5 |
| 10 | 3.15 | d10 | air |  |
| 11 | -63.056 | 1.63 | 1.53071 / 55.69 | element 6 |
| 12 | -8.183 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.39425E-03 | -6.0942E-05 | 1.34243E-06 | -1.29957E-08 |
| 2 | -0.374 | 7.11209E-04 | 3.55068E-05 | -2.54955E-06 | 0 |
| 3 | 0 | -1.1219E-03 | 0 | 0 | 0 |
| 4 | 0 | -9.95014E-04 | -2.7605E-05 | 1.4764E-06 | -2.0923E-08 |
| 6 | 0.37 | -2.393E-03 | 5.30081E-06 | -2.82042E-05 | 0 |
| 7 | 0 | 3.79008E-04 | 5.93252E-05 | -2.51578E-05 | 0 |
| 12 | 0 | 6.34942E-04 | -1.39741E-05 | 4.07374E-07 | -4.92068E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 9.88 | mm | 0.0395 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 19.88 | mm | 0.0795 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
