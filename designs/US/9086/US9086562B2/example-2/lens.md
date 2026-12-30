# Zoom lens, 13 elements, 28.83 to 72.81 mm, f/4.12

- lens: US9086562B2/example-2
- source: US9086562B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.83 to 72.81
- f_number: 4.12
- half_field_deg: 37.35 to 15.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup unit". It has 13
elements and 7 aspheric surfaces. The focal length is 28.83 to 72.81 mm at f/4.12, with a half field
of 37.35 to 15.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d12 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.83 | 4.12 | 37.35 | 1 | 15.594 | 6.87 | 7.931 | 26.207 |
| 2 | 45.51 | 4.12 | 24.54 | 14.87 | 7.003 | 6.653 | 8.148 | 33.491 |
| 3 | 72.81 | 4.12 | 15.88 | 26.404 | 1.5 | 2 | 12.801 | 47.521 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.547 | 1.8 | 1.85505 / 23.78 | element 1 |
| 2 | 35.17 | 9.92 | 1.59489 / 68.62 | element 2 |
| 3 | 179.953 | d3 | air |  |
| 4 | 64.839 | 0.08 | 1.5529 / 45 | element 3, asphere |
| 5 | 53.749 | 1.2 | 1.7469 / 49.22 | element 4 |
| 6 | 13.001 | 7.345 | air |  |
| 7 | -108.03 | 0.9 | 1.80932 / 39.64 | element 5 |
| 8 | 77.336 | 0.5 | air |  |
| 9 | 32.112 | 3.34 | 1.85505 / 23.78 | element 6 |
| 10 | -94.043 | 0.985 | air |  |
| 11 | -34.369 | 0.9 | 1.81081 / 40.73 | element 7, asphere |
| 12 | -151.071 | d12 | air |  |
| 13 | 158.641 | 2.409 | 1.59412 / 67.02 | element 8, asphere |
| 14 | -38.959 | 2.5 | air | asphere |
| 15 | infinity | 1.5 | air | stop |
| 16 | 18.534 | 4 | 1.59489 / 68.62 | element 9 |
| 17 | 35.447 | 3.042 | air |  |
| 18 | -59.987 | 0.8 | 1.91048 / 31.31 | element 10 |
| 19 | 19.94 | 2.04 | 1.56605 / 60.83 | element 11 |
| 20 | 45.432 | 2.267 | air |  |
| 21 | 31.711 | 5.269 | 1.6998 / 55.46 | element 12, asphere |
| 22 | -21.394 | d22 | air | asphere |
| 23 | 88.321 | 0.8 | 1.59412 / 67.02 | element 13 |
| 24 | 29.44 | d24 | air | asphere |
| 25 | infinity | 0.8 | 1.51872 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 8.4058E-06 | -2.4288E-08 | 3.5721E-11 | -8.8178E-14 |
| 11 | 0 | 5.3765E-06 | 4.8312E-08 | -2.9351E-10 | 1.7906E-12 |
| 13 | 0 | -1.4169E-05 | -9.841E-08 | 1.9167E-09 | -8.5597E-12 |
| 14 | 0 | -1.1007E-05 | -7.1114E-08 | 1.5522E-09 | -6.862E-12 |
| 21 | 0 | -2.6511E-05 | 6.349E-08 | -2.3568E-10 | -2.3127E-13 |
| 22 | 0 | 1.2217E-05 | -1.3993E-08 | 3.0883E-10 | -2.0209E-12 |
| 24 | 0 | -2.6181E-06 | 2.1408E-08 | 4.9487E-11 | -2.761E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.83 | mm | 0.115 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 45.51 | mm | 0.182 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 72.81 | mm | 0.291 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Index: the patent says that the index is at the d line, but 10 of the 11 materials are known
  glasses or plastics that have this index at the e line (546.1 nm), and 1 fits the d line. For
  example, 1.51872 is the glass or plastic with 1.51680 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
