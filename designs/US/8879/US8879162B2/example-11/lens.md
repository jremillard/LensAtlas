# Zoom lens, 5 elements, 5.06 to 19.43 mm, f/3.26 to 6.62

- lens: US8879162B2/example-11
- source: US8879162B2
- example: Example 11, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 19.43
- f_number: 3.26 to 6.62
- half_field_deg: 41.61 to 11.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 5 elements and 8 aspheric surfaces. The focal length is 5.06 to 19.43 mm at
f/3.26 to 6.62, with a half field of 41.61 to 11.19 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 5.06 | 3.26 | 41.61 | 13.01 | 8.67 |
| 2 | 9.66 | 4.33 | 22.195 | 5.02 | 12.6 |
| 3 | 19.43 | 6.62 | 11.19 | 0.6 | 20.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.579 | 0.1 | 1.53071 / 55.69 | element 1, asphere |
| 2 | 3.414 | 1.5 | air | asphere |
| 3 | 6.244 | 1.78 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 14 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 3.382 | 1.72 | 1.497 / 81.54 | element 3, asphere |
| 7 | -10.093 | 0.1 | air | asphere |
| 8 | -9.747 | 1 | 1.68893 / 31.07 | element 4, asphere |
| 9 | -15.326 | 0.8 | 1.68893 / 31.07 | element 5 |
| 10 | 35.352 | d10 | air | asphere |
| 11 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.44295E-04 | 2.15075E-05 | -8.11541E-07 | 1.34394E-08 |
| 2 | -0.373 | -1.65892E-03 | 2.11303E-05 | -6.30975E-06 | 0 |
| 3 | 0 | -1E-03 | 0 | 0 | 0 |
| 4 | 0 | -8.15805E-04 | -6.33765E-05 | 1.00141E-05 | -4.42234E-07 |
| 6 | -0.474 | 1.26124E-03 | -6.39958E-05 | 8.12203E-06 | 0 |
| 7 | 0 | 2.8992E-03 | 2.12036E-04 | -4.21957E-05 | 0 |
| 8 | 0 | 3.99596E-03 | 4.04408E-04 | -5.52953E-05 | 0 |
| 10 | 0 | 6.79577E-03 | 4.57237E-04 | 7.73831E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 9.66 | mm | 0.0386 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 19.43 | mm | 0.0777 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
