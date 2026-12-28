# Zoom lens, 14 elements, 18.58 to 53.71 mm, f/4.12 to 6.48

- lens: US12399352B2/example-3
- source: US12399352B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.58 to 53.71
- f_number: 4.12 to 6.48
- half_field_deg: 48.12 to 21.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image-capturing apparatus". It
has 14 elements and 2 aspheric surfaces. The focal length is 18.58 to 53.71 mm at f/4.12 to 6.48,
with a half field of 48.12 to 21.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d10 | d13 | d16 | d21 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.58 | 4.12 | 48.12 | 0.68 | 29.09 | 3.27 | 1.29 | 2.86 | 7.39 | 2.76 | 17.48 |
| 2 | 32.05 | 5.11 | 34.05 | 12.12 | 10.59 | 2.82 | 1.74 | 2.62 | 7.63 | 14.94 | 18.34 |
| 3 | 53.71 | 6.48 | 21.77 | 30.02 | 1.2 | 2.27 | 2.29 | 1.18 | 9.07 | 33.51 | 18.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.488 | 4.01 | 1.62299 / 58.1 | element 1 |
| 2 | 787.505 | d2 | air |  |
| 3 | 93.036 | 1.5 | 1.881 / 40.1 | element 2 |
| 4 | 21.56 | 4.33 | air |  |
| 5 | 67.274 | 1.3 | 1.7725 / 49.6 | element 3 |
| 6 | 18.92 | 6.91 | air |  |
| 7 | -46.884 | 1.2 | 1.497 / 81.6 | element 4 |
| 8 | 49.769 | 0.25 | air |  |
| 9 | 34.412 | 5.29 | 1.91082 / 35.3 | element 5 |
| 10 | -116.738 | d10 | air |  |
| 11 | 25.538 | 3.01 | 1.8042 / 46.5 | element 6 |
| 12 | 130.744 | 2 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 22.282 | 4.28 | 1.61772 / 49.8 | element 7 |
| 15 | -25.543 | 0.7 | 1.90366 / 31.3 | element 8 |
| 16 | 20.283 | d16 | air |  |
| 17 | 26.54 | 0.9 | 1.8707 / 40.7 | element 9 |
| 18 | 15.778 | 4.02 | 1.55032 / 75.5 | element 10 |
| 19 | -53.046 | 0.5 | air |  |
| 20 | 48.504 | 3.69 | 1.90366 / 31.3 | element 11 |
| 21 | -128.074 | d21 | air |  |
| 22 | 39.053 | 1.2 | 1.8707 / 40.7 | element 12 |
| 23 | 18.982 | d23 | air |  |
| 24 | -97.282 | 2.5 | 1.5311 / 55.9 | element 13, asphere |
| 25 | -63.1 | d25 | air | asphere |
| 26 | -51.286 | 3.72 | 1.54072 / 47.2 | element 14 |
| 27 | -36.73 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 24 | 0 | -5.69002E-05 | 6.85123E-07 | -1.19315E-08 | 5.69105E-11 |
| 25 | 0 | -4.72971E-05 | 4.93848E-07 | -7.65618E-09 | 3.03899E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.58 | mm | 0.0743 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.48 | mm | 0.0699 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.12 deg, position 1 | 18.5 | mm | 0.37 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 32.05 | mm | 0.128 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.34 | mm | 0.0734 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 53.71 | mm | 0.215 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 18.85 | mm | 0.0754 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
