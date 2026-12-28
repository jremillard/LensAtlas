# Zoom lens, 11 elements, 5.045 to 58.728 mm, f/2.85 to 3.72

- lens: US7593165B2/example-2
- source: US7593165B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.045 to 58.728
- f_number: 2.85 to 3.72
- half_field_deg: 38.67 to 3.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image sensing apparatus". It
has 11 elements and 5 aspheric surfaces. The focal length is 5.045 to 58.728 mm at f/2.85 to 3.72,
with a half field of 38.67 to 3.69 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.045 | 2.85 | 38.672 | 0.5 | 23.7817 | 1.9247 | 3.0716 | 1.199632 |
| 2 | 17.457 | 3.66 | 12.128 | 13.501 | 9.0898 | 4.5351 | 5.5886 | 1.199753 |
| 3 | 58.728 | 3.723 | 3.687 | 25.2626 | 2.114 | 4.1011 | 6.5018 | 1.19853 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.395 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 26.56 | 4.9 | 1.48749 / 70.45 | element 2 |
| 3 | 523.361 | 0.1 | air |  |
| 4 | 26.474 | 3.3 | 1.8042 / 46.49 | element 3 |
| 5 | 84.037 | d5 | air |  |
| 6 | 44.137 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 8.745 | 4.3 | air |  |
| 8 | -18.437 | 0.7 | 1.713 / 53.93 | element 5 |
| 9 | 12.11 | 1.4 | air |  |
| 10 | 15.082 | 2 | 1.92286 / 20.88 | element 6 |
| 11 | 62.42 | d11 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 16.978 | 1.7 | 1.8061 / 40.71 | element 7, asphere |
| 14 | -42.885 | 2.3 | air |  |
| 15 | 24.047 | 2 | 1.84666 / 23.78 | element 8 |
| 16 | 7.899 | 3.2 | 1.51823 / 58.96 | element 9 |
| 17 | -11.468 | d17 | air |  |
| 18 | 45.212 | 2.6 | 1.607 / 27.1 | element 10, asphere |
| 19 | 6.247 | d19 | air | asphere |
| 20 | 29.985 | 3.6 | 1.53048 / 55.72 | element 11, asphere |
| 21 | -10.329 | 3.121 | air | asphere |
| 22 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.2969E-04 | -3.0803E-06 | 2.957E-07 | -1.0851E-08 |
| 18 | 0 | -3.5251E-04 | 3.6953E-05 | -2.7487E-06 | 1.0236E-07 |
| 19 | 0 | -1.8125E-04 | 9.0172E-05 | -8.9051E-06 | 3.3805E-07 |
| 20 | 0 | 6.9924E-04 | 3.5395E-05 | -1.2193E-06 | 2.5073E-08 |
| 21 | 0 | 6.1531E-04 | 4.6297E-05 | -1.8354E-06 | 5.167E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.045 | mm | 0.0202 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2001 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.672 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 17.457 | mm | 0.0698 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2002 | mm | 0.00873 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 58.728 | mm | 0.235 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2002 | mm | 0.0294 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
