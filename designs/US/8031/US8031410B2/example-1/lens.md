# Zoom lens, 7 elements, 5 to 21.74 mm, f/2.84 to 6

- lens: US8031410B2/example-1
- source: US8031410B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 21.74
- f_number: 2.84 to 6
- half_field_deg: 42.52 to 10.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 6 aspheric surfaces. The focal length is 5 to 21.74 mm at f/2.84
to 6, with a half field of 42.52 to 10.01 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5 | 2.84 | 42.52 | 16.91 | 6.35 | 0.75 |
| 2 | 11.5 | 4.09 | 18.765 | 4.67 | 6.76 | 5.19 |
| 3 | 21.74 | 6 | 10.01 | 0.1 | 7.54 | 11.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -500 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 5.921 | 1.9 | air | asphere |
| 3 | 17.188 | 1.73 | 2.1022 / 16.8 | element 2, asphere |
| 4 | 67.084 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 5.295 | 2.4 | 1.51633 / 64.14 | element 3, asphere |
| 7 | 21.396 | 0.5 | 1.90366 / 31.32 | element 4 |
| 8 | 4.929 | 2.15 | 1.56883 / 56.36 | element 5 |
| 9 | -24.678 | 0.1 | air |  |
| 10 | 11.351 | 1.57 | 1.497 / 81.54 | element 6 |
| 11 | -51.004 | d11 | air |  |
| 12 | -3.4 | 1 | 1.497 / 81.54 | element 7, asphere |
| 13 | -5.582 | d13 | air |  |
| 14 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.87813E-04 | 2.47626E-05 | -6.27904E-07 | 4.8446E-09 |
| 2 | 0 | -1.04797E-03 | 2.14391E-05 | 3.92387E-07 | -4.18151E-08 |
| 3 | 0 | -8.7478E-04 | 0 | 0 | 0 |
| 4 | 0 | -7.87833E-04 | 0 | 0 | 0 |
| 6 | -0.361 | -3.40502E-04 | 5.75448E-06 | -2.15507E-07 | 0 |
| 12 | -0.348 | -7.14649E-04 | -2.6968E-05 | -6.73354E-06 | 5.90625E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.25 | mm | 0.009 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.52 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 21.74 | mm | 0.087 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.13 | mm | 0.0525 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
