# Zoom lens, 16 elements, 24.74 to 157.66 mm, f/4.06 to 5.77

- lens: US8922699B2/embodiment-2
- source: US8922699B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.74 to 157.66
- f_number: 4.06 to 5.77
- half_field_deg: 30.07 to 4.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 16
elements and 6 aspheric surfaces. The focal length is 24.74 to 157.66 mm at f/4.06 to 5.77, with a
half field of 30.07 to 4.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 24.74 | 4.06 | 30.07 | 1.2 | 27.64 | 0.997 | 13.481 |
| 2 | 62.45 | 5.06 | 11.97 | 15.636 | 13.204 | 6.047 | 8.431 |
| 3 | 157.66 | 5.77 | 4.77 | 26.34 | 2.5 | 4.213 | 10.265 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.5477 | 1.4 | 1.92068 / 24.3 | element 1 |
| 2 | 39.5533 | 7.821 | 1.497 / 81.6 | element 2 |
| 3 | -317.2744 | 0.3 | air |  |
| 4 | 36.2958 | 4.7 | 1.618 / 63.4 | element 3 |
| 5 | 142.8279 | d5 | air |  |
| 6 | 69.5339 | 1.1 | 1.88202 / 37.2 | element 4, asphere |
| 7 | 14.0945 | 4.438 | air | asphere |
| 8 | -36.1035 | 0.8 | 2.001 / 29.1 | element 5 |
| 9 | 73.9817 | 0.5 | air |  |
| 10 | 28.9431 | 2.531 | 2.10655 / 17.1 | element 6 |
| 11 | -71.2168 | 0.852 | air |  |
| 12 | -24.642 | 0.8 | 1.83481 / 42.7 | element 7 |
| 13 | 102.1813 | d13 | air |  |
| 14 | infinity | 1.2 | air | stop |
| 15 | 18.1819 | 3.639 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -103.4874 | 2.5 | air | asphere |
| 17 | 34.1068 | 4.249 | 1.62263 / 58.2 | element 9, asphere |
| 18 | -22.6219 | 0.8 | 1.84666 / 23.8 | element 10 |
| 19 | -45.2438 | 0.5 | air |  |
| 20 | 44.6734 | 0.8 | 2.001 / 29.1 | element 11 |
| 21 | 11.3651 | 3.59 | 1.62004 / 36.3 | element 12 |
| 22 | -62.8607 | d22 | air |  |
| 23 | 115.0018 | 2.954 | 1.84666 / 23.8 | element 13 |
| 24 | -14.748 | 0.8 | 1.88202 / 37.2 | element 14 |
| 25 | 18.432 | d25 | air | asphere |
| 26 | 61.634 | 3.84 | 1.51742 / 52.2 | element 15 |
| 27 | -25.5238 | 0.6 | air |  |
| 28 | -19.7926 | 1.1 | 2.001 / 29.1 | element 16 |
| 29 | -37.5637 | 19.869 | air |  |
| 30 | infinity | 2 | 1.5168 / 64.2 |  |
| 31 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.83901E-06 | -2.36246E-09 | -2.48384E-10 | 1.27101E-12 |
| 7 | 0 | 1.13294E-05 | 8.0931E-08 | 0 | 0 |
| 15 | -1.8468 | 2.12827E-05 | 8.60266E-08 | 3.16062E-10 | 9.36198E-13 |
| 16 | 0 | 2.16975E-05 | 1.08126E-07 | 0 | 0 |
| 17 | 0 | -1.20606E-05 | 5.04612E-08 | -9.72351E-10 | 3.87902E-12 |
| 25 | 0 | -1.33198E-05 | -3.94224E-08 | 7.38435E-11 | -2.65679E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.74 | mm | 0.099 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 62.45 | mm | 0.25 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 157.66 | mm | 0.631 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
