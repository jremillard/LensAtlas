# Zoom lens, 11 elements, 6.452 to 23.998 mm, f/3.66 to 4.87

- lens: US8089702B2/embodiment-4
- source: US8089702B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.452 to 23.998
- f_number: 3.66 to 4.87
- half_field_deg: 32.16 to 8.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 11
elements and 7 aspheric surfaces. The focal length is 6.452 to 23.998 mm at f/3.66 to 4.87, with a
half field of 32.16 to 8.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 6.452 | 3.66 | 32.161 | 0.5 | 6.283 | 7.71 | 1.41 |
| 2 | 11.095 | 3.86 | 18.913 | 3.637 | 3.146 | 4.976 | 4.144 |
| 3 | 23.998 | 4.87 | 8.876 | 6.383 | 0.4 | 0.692 | 8.428 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.215 | 0.6 | 1.92286 / 20.9 | element 1 |
| 2 | 10.751 | 1.55 | air |  |
| 3 | infinity | 7.9 | 1.90366 / 42.984 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 10.682 | 2.207 | 1.6935 / 53.2 | element 2, asphere |
| 6 | -21.178 | d6 | air | asphere |
| 7 | -60.002 | 0.6 | 1.85135 / 40.1 | element 3, asphere |
| 8 | 6.25 | 0.709 | air | asphere |
| 9 | -74.839 | 0.43 | 1.883 / 40.8 | element 4 |
| 10 | 7.153 | 1.463 | 1.84666 / 23.8 | element 5 |
| 11 | -12.18 | 0.296 | air |  |
| 12 | -6.724 | 0.43 | 1.883 / 40.8 | element 6 |
| 13 | -216.455 | d13 | air |  |
| 14 | 13.02 | 1.399 | 1.58313 / 59.5 | element 7, asphere |
| 15 | -12.311 | 0.2 | air | asphere |
| 16 | infinity | 1.5 | air | stop |
| 17 | infinity | d17 | air |  |
| 18 | 12.511 | 1.993 | 1.58313 / 59.5 | element 8, asphere |
| 19 | -6.573 | 0.43 | 1.71736 / 29.5 | element 9 |
| 20 | -12.457 | d20 | air |  |
| 21 | 16.782 | 0.43 | 2.00069 / 25.5 | element 10 |
| 22 | 5.958 | 1.7 | air |  |
| 23 | 9.153 | 1.801 | 1.48749 / 70.4 | element 11 |
| 24 | -205.292 | 6.769 | air |  |
| 25 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 26 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.357 | -8.699E-05 | 8.149E-07 | -1.599E-08 | -1.437E-09 |
| 6 | -0.393 | 1.591E-05 | 2.048E-06 | -8.258E-08 | -5.81E-12 |
| 7 | 0 | -4.497E-04 | 9.678E-05 | -6.634E-06 | 2.153E-07 |
| 8 | 0 | -1.143E-03 | 9.652E-05 | -5.147E-06 | 2.086E-07 |
| 14 | -1.561 | -1.1E-04 | 2.478E-05 | -3.208E-07 | 1.441E-07 |
| 15 | -1.391 | 7.858E-05 | 2.437E-05 | -4.808E-07 | 1.554E-07 |
| 18 | 0 | -1.908E-04 | 4.399E-06 | -4.306E-07 | 1.996E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.452 | mm | 0.0258 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 11.095 | mm | 0.0444 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 23.998 | mm | 0.096 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
