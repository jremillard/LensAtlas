# Zoom lens, 14 elements, 24.73 to 67.91 mm, f/4.68

- lens: US9042030B2/embodiment-2
- source: US9042030B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.73 to 67.91
- f_number: 4.68
- half_field_deg: 42.23 to 16.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 9 aspheric surfaces. The focal length is 24.73 to 67.91 mm at f/4.68, with a half field
of 42.23 to 16.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.73 | 4.68 | 42.23 | 0.8 | 23.72 | 5.58 | 6.19 | 19.549682 |
| 2 | 46.25 | 4.68 | 24.02 | 17.88 | 8.4 | 3.22 | 8.55 | 32.863751 |
| 3 | 67.91 | 4.68 | 16.75 | 31 | 2.07 | 2 | 9.77 | 42.589725 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.07 | 1.9 | 1.8467 / 23.78 | element 1 |
| 2 | 63.15 | 8.62 | 1.618 / 63.39 | element 2 |
| 3 | 3540.43 | d3 | air |  |
| 4 | 110.93 | 1.2 | 1.882 / 37.22 | element 3, asphere |
| 5 | 17.35 | 6.99 | air | asphere |
| 6 | -172.53 | 0.8 | 1.8042 / 46.5 | element 4 |
| 7 | 51.96 | 0.4 | air |  |
| 8 | 30.98 | 3.8 | 1.9229 / 20.88 | element 5 |
| 9 | 597.12 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 29.41 | 1.74 | 1.8514 / 40.1 | element 6, asphere |
| 12 | 41.82 | 3.16 | air | asphere |
| 13 | 198.08 | 2.06 | 1.6935 / 53.2 | element 7 |
| 14 | -85.8 | 1.91 | air | asphere |
| 15 | -92.26 | 0.95 | 1.7552 / 27.53 | element 8 |
| 16 | 18.23 | 4.59 | 1.497 / 81.61 | element 9 |
| 17 | -47.16 | 4.41 | air |  |
| 18 | 68.2 | 5.17 | 1.7738 / 47.17 | element 10, asphere |
| 19 | -22.38 | d19 | air | asphere |
| 20 | 61.66 | 0.8 | 1.6968 / 55.46 | element 11, asphere |
| 21 | 23.05 | d21 | air | asphere |
| 22 | -183.84 | 2.26 | 1.7725 / 49.62 | element 12 |
| 23 | -80 | 0.9 | 1.6584 / 50.85 | element 13 |
| 24 | 125.88 | 2.36 | air |  |
| 25 | -66.46 | 1 | 1.4875 / 70.44 | element 14 |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -8.058 | -5.7046E-08 | -6.52058E-09 | 7.91579E-12 | 4.79709E-15 |
| 5 | 0 | -2.00993E-06 | 8.303E-09 | -1.61384E-10 | 6.77602E-14 |
| 11 | 0 | -7.33069E-06 | -4.023E-07 | 6.10524E-09 | -2.95338E-11 |
| 12 | 0 | 1.02927E-05 | -4.65177E-07 | 8.48917E-09 | -4.18514E-11 |
| 14 | 0 | 1.86776E-06 | 9.22479E-08 | -1.77823E-09 | 1.00263E-11 |
| 18 | 0 | -1.6027E-05 | 3.97735E-08 | -4.30743E-10 | 2.22297E-12 |
| 19 | 0 | 4.01345E-06 | 2.99567E-08 | -5.57328E-10 | 2.22913E-12 |
| 20 | 0 | 5.74095E-06 | -4.23709E-09 | -8.91308E-10 | 2.95081E-12 |
| 21 | 0 | 7.57849E-06 | -2.78686E-08 | -7.64401E-10 | 2.60881E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.73 | mm | 0.0989 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.47 | mm | 0.0779 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 46.25 | mm | 0.185 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.8 | mm | 0.131 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 67.91 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.58 | mm | 0.17 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_1` (calculated 19.5497): printed Bf 19.47 not reproduced by the printed
  2-decimal table (calc 19.55); rows read correctly.
