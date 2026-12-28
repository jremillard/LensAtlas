# Zoom lens, 9 elements, 6.25 to 14.4 mm, f/3.93 to 6

- lens: US7859765B2/example-13
- source: US7859765B2
- example: Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.25 to 14.4
- f_number: 3.93 to 6
- half_field_deg: 34.8 to 14.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.25 to 14.4 mm at f/3.93
to 6, with a half field of 34.8 to 14.32 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d9 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.25 | 3.93 | 34.795 | 0.4 | 13.07 | 3.13 | 7.95 |
| 2 | 11.1 | 5.22 | 18.67 | 3.28 | 4.35 | 2.5 | 14.4 |
| 3 | 14.4 | 6 | 14.32 | 2.66 | 1.83 | 3.72 | 16.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.85135 / 40.1 | element 1 |
| 2 | 7.333 | 1.52 | air | asphere |
| 3 | infinity | 6.1 | 1.883 / 40.76 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 39.616 | 1.5 | 1.80139 / 45.45 | element 2, asphere |
| 6 | -20.144 | d6 | air | asphere |
| 7 | -20.151 | 0.8 | 1.883 / 40.76 | element 3 |
| 8 | 11.329 | 1.54 | 1.82114 / 24.06 | element 4 |
| 9 | -275.016 | d9 | air | asphere |
| 10 | infinity | -0.5 | air | stop |
| 11 | 5.454 | 2.3 | 1.58313 / 59.38 | element 5, asphere |
| 12 | 6.541 | 0.3 | air |  |
| 13 | 6.669 | 0.6 | 1.84666 / 23.78 | element 6 |
| 14 | 4.423 | 2.5 | 1.59201 / 67.02 | element 7 |
| 15 | -125.446 | d15 | air | asphere |
| 16 | -14.975 | 1 | 1.56732 / 42.82 | element 8, asphere |
| 17 | 264.294 | 1.5 | 1.497 / 81.54 | element 9 |
| 18 | -19.957 | d18 | air |  |
| 19 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 20 | infinity | 0.3 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.043 | 1.17983E-04 | 6.5592E-06 | -4.98744E-07 | 1.30306E-08 |
| 5 | 0 | -1.66741E-04 | -1.72272E-06 | -1.85162E-06 | 0 |
| 6 | 17.698 | -1.04265E-04 | 9.53257E-06 | -2.47236E-06 | 6.91668E-08 |
| 9 | 0 | 4.52346E-05 | 4.42125E-07 | 1.29363E-07 | -1.0153E-08 |
| 11 | 0 | -8.78437E-05 | 2.23735E-06 | -4.95027E-08 | 0 |
| 15 | 0 | 1.32099E-03 | 2.73111E-05 | 5E-06 | 0 |
| 16 | 0 | 9.50164E-05 | 4.5697E-06 | 1.0911E-06 | -6.15435E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.25 | mm | 0.025 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.26 | mm | 0.037 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.795 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 11.1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.72 | mm | 0.0629 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 14.4 | mm | 0.0576 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 17.66 | mm | 0.0706 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
