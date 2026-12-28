# Zoom lens, 6 elements, 3.98 to 15.29 mm, f/3.02 to 6.58

- lens: US8879162B2/example-18
- source: US8879162B2
- example: Example 18, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.98 to 15.29
- f_number: 3.02 to 6.58
- half_field_deg: 47.84 to 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 10 aspheric surfaces. The focal length is 3.98 to 15.29 mm at
f/3.02 to 6.58, with a half field of 47.84 to 13.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 3.98 | 3.02 | 47.84 | 10.68 | 3.42 | 3.16 |
| 2 | 7.59 | 4.17 | 27.235 | 4.37 | 8.22 | 2.97 |
| 3 | 15.29 | 6.58 | 13.805 | 0.75 | 17.83 | 3.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.202 | 0.5 | 1.6779 / 55.34 | element 1, asphere |
| 2 | 4.4 | 1.94 | air | asphere |
| 3 | 6.492 | 1.57 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 12 | d4 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | 3.301 | 1.9 | 1.58313 / 59.38 | element 3, asphere |
| 7 | -16.541 | 0.1 | air | asphere |
| 8 | 8.526 | 0.59 | 1.63493 / 23.9 | element 4, asphere |
| 9 | 3.047 | d9 | air | asphere |
| 10 | 79.862 | 1.6 | 1.5311 / 55.91 | element 5 |
| 11 | -11.016 | d11 | air | asphere |
| 12 | -20 | 0.6 | 1.5311 / 55.91 | element 6, asphere |
| 13 | -20 | 0.3 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.1422E-04 | -7.42017E-06 | 0 | 0 |
| 2 | 0 | -6.80257E-04 | 1.85395E-05 | 3.27506E-06 | 0 |
| 3 | 0 | -1.25677E-03 | -6.59311E-05 | 1.00599E-05 | -3.61301E-07 |
| 4 | 0 | -9.61788E-04 | -5.19308E-05 | 6.13359E-06 | -3.15407E-07 |
| 6 | -0.425 | 1.40059E-03 | 2.54645E-04 | -8.89659E-06 | 0 |
| 7 | 0 | 7.87603E-03 | -2.36842E-03 | 1.09604E-04 | 0 |
| 8 | 0 | -5.47498E-04 | -2.75797E-03 | 0 | 0 |
| 9 | 0 | -3.10134E-03 | -1.00404E-04 | 0 | 0 |
| 11 | 0 | 3.19804E-04 | -8.29338E-07 | -3.58347E-07 | 1.14196E-08 |
| 12 | 0 | 3.00631E-04 | -7.68117E-05 | 2.34649E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.98 | mm | 0.0159 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 7.59 | mm | 0.0304 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 15.29 | mm | 0.0612 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
