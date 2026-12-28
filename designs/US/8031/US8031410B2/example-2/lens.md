# Zoom lens, 6 elements, 5 to 21.74 mm, f/2.91 to 6

- lens: US8031410B2/example-2
- source: US8031410B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 21.74
- f_number: 2.91 to 6
- half_field_deg: 39.84 to 9.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 7 aspheric surfaces. The focal length is 5 to 21.74 mm at f/2.91
to 6, with a half field of 39.84 to 9.43 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 5 | 2.91 | 39.835 | 19 | 6.66 | 2.11 |
| 2 | 11.5 | 4.12 | 17.735 | 5.82 | 6.97 | 7.46 |
| 3 | 21.74 | 6 | 9.425 | 0.97 | 7.82 | 15.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -500 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 5.86 | 1.9 | air | asphere |
| 3 | 13.76 | 1.73 | 2.1022 / 16.8 | element 2, asphere |
| 4 | 33.656 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.825 | 2.4 | 1.51633 / 64.14 | element 3, asphere |
| 7 | 15.418 | 0.5 | 1.90366 / 31.32 | element 4 |
| 8 | 4.413 | 2.15 | 1.60738 / 56.81 | element 5 |
| 9 | -13.268 | d9 | air | asphere |
| 10 | -3.4 | 1 | 1.497 / 81.54 | element 6, asphere |
| 11 | -4.386 | d11 | air |  |
| 12 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.51426E-04 | 3.64633E-05 | -8.44796E-07 | 5.69497E-09 |
| 2 | 0 | -1.10927E-03 | 3.9969E-05 | 8.63183E-07 | -6.28724E-08 |
| 3 | 0 | -7.22676E-04 | 7.30897E-06 | -1.56744E-07 | -6.40406E-09 |
| 4 | 0 | -6.53589E-04 | 3.99974E-06 | -1.88627E-07 | -4.8697E-09 |
| 6 | -0.345 | -3.22516E-04 | 2.22027E-06 | 1.08211E-07 | 0 |
| 9 | 11.771 | 1.00828E-03 | 3.77184E-05 | -1.37351E-06 | 3.89816E-07 |
| 10 | -0.399 | -1.07359E-03 | -8.5442E-05 | 1.62897E-06 | -1.00663E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.62 | mm | 0.0145 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.835 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.97 | mm | 0.0359 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 21.74 | mm | 0.087 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 16.68 | mm | 0.0667 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
