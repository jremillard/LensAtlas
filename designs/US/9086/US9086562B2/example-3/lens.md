# Zoom lens, 13 elements, 28.84 to 72.77 mm, f/4.12

- lens: US9086562B2/example-3
- source: US9086562B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 72.77
- f_number: 4.12
- half_field_deg: 37.39 to 15.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup unit". It has 13
elements and 7 aspheric surfaces. The focal length is 28.84 to 72.77 mm at f/4.12, with a half field
of 37.39 to 15.87 degrees. The table gives 3 positions.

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
| 1 | 28.84 | 4.12 | 37.39 | 1 | 16.841 | 8.387 | 7.639 | 25 |
| 2 | 45.5 | 4.12 | 24.49 | 14.9 | 7.54 | 7.973 | 8.052 | 32.411 |
| 3 | 72.77 | 4.12 | 15.87 | 27.265 | 1.5 | 2 | 14.026 | 45.868 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.216 | 1.8 | 1.85505 / 23.78 | element 1 |
| 2 | 36.564 | 10.123 | 1.59489 / 68.62 | element 2 |
| 3 | 178.753 | d3 | air |  |
| 4 | 54.695 | 0.08 | 1.5529 / 45 | element 3, asphere |
| 5 | 51.974 | 1.2 | 1.7469 / 49.22 | element 4 |
| 6 | 12.716 | 6.868 | air |  |
| 7 | 178.488 | 0.9 | 1.80932 / 39.64 | element 5 |
| 8 | 59.518 | 0.5 | air |  |
| 9 | 30.758 | 3.36 | 1.85505 / 23.78 | element 6 |
| 10 | -192.704 | 0.821 | air |  |
| 11 | -42.293 | 0.9 | 1.81081 / 40.73 | element 7, asphere |
| 12 | 326.416 | d12 | air |  |
| 13 | 154.68 | 2.5 | 1.59412 / 67.02 | element 8, asphere |
| 14 | -34.245 | 2.5 | air | asphere |
| 15 | infinity | 1.5 | air | stop |
| 16 | 17.749 | 3.38 | 1.59489 / 68.62 | element 9 |
| 17 | 26.537 | 3.314 | air |  |
| 18 | -39.647 | 0.8 | 1.91048 / 31.31 | element 10 |
| 19 | 24.708 | 1.709 | 1.56605 / 60.83 | element 11 |
| 20 | 51.79 | 1.978 | air |  |
| 21 | 33.692 | 5.3 | 1.6998 / 55.46 | element 12, asphere |
| 22 | -19.843 | d22 | air | asphere |
| 23 | 60.088 | 0.8 | 1.62518 / 58.16 | element 13 |
| 24 | 30.044 | d24 | air | asphere |
| 25 | infinity | 0.8 | 1.51872 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 5.0546E-06 | -1.7334E-08 | -1.8301E-11 | -1.8655E-14 |
| 11 | 0 | 1.439E-05 | 5.5009E-08 | -3.2665E-10 | 3.686E-12 |
| 13 | 0 | -1.9661E-05 | -1.4548E-07 | 2.5632E-09 | -2.9517E-11 |
| 14 | 0 | -1.4865E-05 | -1.1865E-07 | 2.1201E-09 | -2.5218E-11 |
| 21 | 0 | -2.9002E-05 | 7.7558E-08 | -3.1421E-10 | 3.8183E-13 |
| 22 | 0 | 1.1577E-05 | 4.4953E-09 | 1.5574E-10 | -8.4765E-13 |
| 24 | 0 | -1.9843E-06 | 1.717E-08 | 2.9567E-11 | -1.2916E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 45.5 | mm | 0.182 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 72.77 | mm | 0.291 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Index: the patent says that the index is at the d line, but 11 of the 12 materials are known
  glasses or plastics that have this index at the e line (546.1 nm), and 1 fits the d line. For
  example, 1.51872 is the glass or plastic with 1.51680 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
