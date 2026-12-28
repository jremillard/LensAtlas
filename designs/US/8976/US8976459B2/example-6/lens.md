# Zoom lens, 12 elements, 5.06 to 24.29 mm, f/1.53 to 2.44

- lens: US8976459B2/example-6
- source: US8976459B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 1.53 to 2.44
- half_field_deg: 38.16 to 8.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 5 aspheric surfaces. The focal length is 5.06 to 24.29 mm at f/1.53 to
2.44, with a half field of 38.16 to 8.81 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 1.53 | 38.155 | 0.3 | 19.28 | 1.2 | 2 | 3.29 |
| 2 | 11.08 | 1.87 | 19.47 | 6.5 | 7.62 | 2.29 | 2.61 | 5.01 |
| 3 | 24.29 | 2.44 | 8.815 | 14.01 | 1.86 | 5.5 | 4.52 | 3.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.56 | 0.6 | 1.94595 / 17.98 | element 1 |
| 2 | 20 | 3.03 | 1.72916 / 54.68 | element 2 |
| 3 | 368.464 | d3 | air |  |
| 4 | 137.85 | 0.4 | 1.883 / 40.76 | element 3 |
| 5 | 7.513 | 4 | air |  |
| 6 | -20.769 | 0.4 | 1.883 / 40.76 | element 4 |
| 7 | 59.452 | 0.1 | air |  |
| 8 | 20.577 | 1.46 | 1.94595 / 17.98 | element 5 |
| 9 | -128.295 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 8.479 | 2.16 | 1.85135 / 40.1 | element 6, asphere |
| 12 | 651.837 | 0.1 | air | asphere |
| 13 | 9.89 | 1.71 | 2.001 / 29.13 | element 7 |
| 14 | 26.407 | 0.4 | 1.92286 / 20.88 | element 8 |
| 15 | 5.352 | 1.13 | air |  |
| 16 | 15.498 | 0.4 | 1.78472 / 25.68 | element 9 |
| 17 | 6.743 | 2.8 | 1.59201 / 67.02 | element 10 |
| 18 | -15.973 | d18 | air | asphere |
| 19 | 320.997 | 0.4 | 1.497 / 81.54 | element 11 |
| 20 | 8.351 | d20 | air | asphere |
| 21 | 9.152 | 1.7 | 1.58313 / 59.38 | element 12, asphere |
| 22 | 100 | d22 | air |  |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.4341E-04 | 1.79378E-06 | -1.4806E-08 | 0 |
| 12 | 0 | 1.27989E-04 | 2.96546E-06 | -2.98199E-08 | 0 |
| 18 | 0 | -1.63967E-04 | -9.00192E-07 | 1.68214E-08 | 0 |
| 20 | 0 | 1.56603E-04 | 2.92596E-06 | -8.64059E-07 | 0 |
| 21 | 0 | 2.55327E-05 | 5.81309E-07 | -2.569E-08 | -7.7028E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 11.08 | mm | 0.0443 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
