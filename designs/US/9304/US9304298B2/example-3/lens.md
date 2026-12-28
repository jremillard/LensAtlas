# Zoom lens, 9 elements, 3.82 to 18.35 mm, f/3.86 to 5.49

- lens: US9304298B2/example-3
- source: US9304298B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.82 to 18.35
- f_number: 3.86 to 5.49
- half_field_deg: 45.22 to 10.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 10 aspheric surfaces. The focal length is 3.82 to 18.35 mm at f/3.86 to
5.49, with a half field of 45.22 to 10.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d11 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.82 | 3.86 | 45.215 | 0.5 | 9.39 | 5.84 | 2.4 | 1.45 |
| 2 | 8.37 | 4.91 | 23.135 | 4 | 5.89 | 1.93 | 3.59 | 4.17 |
| 3 | 18.35 | 5.49 | 10.745 | 8.99 | 0.9 | 0.9 | 4.2 | 4.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 2.001 / 29.13 | element 1 |
| 2 | 9.68 | 1.97 | air |  |
| 3 | infinity | 8.1 | 1.92286 / 20.88 |  |
| 4 | infinity | 0.15 | air |  |
| 5 | 11.43 | 2.83 | 1.61881 / 63.85 | element 2, asphere |
| 6 | -11.133 | d6 | air | asphere |
| 7 | -24.279 | 0.5 | 1.8537 / 40.58 | element 3, asphere |
| 8 | 4.179 | 1.26 | air | asphere |
| 9 | 14.302 | 1.78 | 2.103 / 18.05 | element 4, asphere |
| 10 | 4710.816 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 6.409 | 2.44 | 1.61881 / 63.85 | element 5, asphere |
| 13 | -13.508 | 2.39 | air | asphere |
| 14 | 29.992 | 0.4 | 2.001 / 29.13 | element 6 |
| 15 | 4.349 | 2.39 | 1.48749 / 70.23 | element 7 |
| 16 | -8.597 | d16 | air |  |
| 17 | -20.612 | 0.4 | 1.7859 / 44.2 | element 8 |
| 18 | 7.299 | d18 | air |  |
| 19 | 11.03 | 3.09 | 1.53071 / 55.69 | element 9, asphere |
| 20 | -9.161 | 2 | air | asphere |
| 21 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.94 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.79432E-04 | -4.29538E-07 | 1.90394E-08 | -4.62468E-10 |
| 6 | 0 | 1.467586E-04 | 1.73874E-07 | 0 | 0 |
| 7 | 0 | -1.45072E-04 | -4.84437E-05 | -2.95716E-08 | 4.62249E-08 |
| 8 | 0 | -1.78443E-03 | 2.94906E-05 | -1.40099E-05 | 2.0305E-09 |
| 9 | 0 | -9.30675E-04 | 7.17812E-05 | 8.73913E-07 | -2.09447E-07 |
| 10 | 0 | -1.09602E-03 | 3.04657E-05 | -1.22498E-07 | 0 |
| 12 | 0 | -4.30124E-04 | 2.72025E-06 | 0 | 0 |
| 13 | 0 | 6.524E-04 | -3.16143E-06 | 3.85219E-07 | 0 |
| 19 | 0 | 1.58687E-04 | 7.76641E-06 | -1.05484E-07 | 0 |
| 20 | 0 | 1.20347E-03 | -4.02664E-06 | 1.03124E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.82 | mm | 0.0153 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.215 deg, position 1 | 3.24 | mm | 0.0648 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 8.37 | mm | 0.0335 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.135 deg, position 2 | 3.86 | mm | 0.0772 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 18.35 | mm | 0.0734 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.745 deg, position 3 | 3.86 | mm | 0.0772 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
