# Zoom lens, 13 elements, 8.16 to 24.5 mm, f/4.08

- lens: US11221463B2/example-1
- source: US11221463B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.16 to 24.5
- f_number: 4.08
- half_field_deg: 57.28 to 23.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 7 aspheric surfaces. The focal length is 8.16 to 24.5 mm at f/4.08,
with a half field of 57.28 to 23.81 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d9 | d19 |
|---|---|---|---|---|---|---|
| 1 | 8.16 | 4.08 | 57.285 | 26.79 | 25.95 | 1 |
| 2 | 14.14 | 4.08 | 38.1 | 9.05 | 15.6 | 15.12 |
| 3 | 24.5 | 4.08 | 23.81 | 2 | 5.8 | 36.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.324 | 2.4 | 1.7725 / 49.6 | element 1 |
| 2 | 21.5 | 2 | air |  |
| 3 | 21.782 | 2.5 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 10.845 | 13.11 | air | asphere |
| 5 | -168.644 | 1.8 | 1.437 / 95.1 | element 3 |
| 6 | 22.385 | 5.92 | 1.90043 / 37.37 | element 4 |
| 7 | 58.041 | d7 | air |  |
| 8 | 32.39 | 3.7 | 1.497 / 81.54 | element 5, asphere |
| 9 | 190.525 | d9 | air | asphere |
| 10 | infinity | 1.3 | air | stop |
| 11 | 16.64 | 4.28 | 1.55032 / 75.5 | element 6 |
| 12 | -178.311 | 0.94 | air |  |
| 13 | 21.892 | 3.66 | 1.437 / 95.1 | element 7 |
| 14 | -38.206 | 1 | 1.755 / 52.32 | element 8 |
| 15 | 20.718 | 1.5 | air |  |
| 16 | 39.654 | 3.75 | 1.497 / 81.61 | element 9, asphere |
| 17 | -14.487 | 0.9 | 1.816 / 46.62 | element 10 |
| 18 | 18.375 | 3.5 | 1.53172 / 48.84 | element 11 |
| 19 | -16.268 | d19 | air |  |
| 20 | 83.001 | 5.22 | 1.4971 / 81.56 | element 12, asphere |
| 21 | -24.439 | 1 | air | asphere |
| 22 | -24.608 | 0.8 | 2.001 / 29.13 | element 13 |
| 23 | -38.147 | 15.98 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.60952E-05 | -5.33431E-08 | -9.2187E-11 | 0 |
| 4 | -0.721 | 1.53147E-05 | 8.82411E-08 | -1.45622E-09 | 1.91847E-12 |
| 8 | 0 | 1.9555E-06 | 2.23755E-07 | 0 | 0 |
| 9 | 0 | 1.17203E-05 | 2.46583E-07 | 0 | 0 |
| 16 | 0 | -5.12474E-05 | -3.39368E-08 | -5.78608E-11 | 0 |
| 20 | 0 | 1.6543E-05 | -7.13193E-08 | 0 | 0 |
| 21 | 0 | 3.54655E-05 | -1.23803E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.285 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 14.14 | mm | 0.0566 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 24.5 | mm | 0.098 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
