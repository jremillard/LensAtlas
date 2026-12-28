# Zoom lens, 7 elements, 6.54 to 25.1 mm, f/2.74 to 6.14

- lens: US8477230B2/example-3
- source: US8477230B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.54 to 25.1
- f_number: 2.74 to 6.14
- half_field_deg: 35.28 to 8.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 7 elements and 6 aspheric surfaces. The focal length
is 6.54 to 25.1 mm at f/2.74 to 6.14, with a half field of 35.28 to 8.54 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.54 | 2.74 | 35.28 | 14.1 | 3.7 | 3.26 |
| 2 | 13.47 | 4.06 | 15.605 | 4.8 | 9.81 | 2.42 |
| 3 | 25.1 | 6.14 | 8.535 | 0.3 | 18.46 | 2.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.787 | 0.76 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 11.152 | 0.7 | 1.63494 / 23.22 | element 2, asphere |
| 3 | 24.628 | d3 | air | asphere |
| 4 | 6.036 | 1.42 | 1.7432 / 49.34 | element 3, asphere |
| 5 | -26.893 | 0.11 | air | asphere |
| 6 | infinity | 0.08 | air | stop |
| 7 | 12.034 | 1.2 | 1.8061 / 40.92 | element 4 |
| 8 | -9.091 | 0.97 | 1.72151 / 29.23 | element 5 |
| 9 | 3.932 | d9 | air |  |
| 10 | -20 | 1.76 | 1.52542 / 55.78 | element 6 |
| 11 | -5.895 | d11 | air | asphere |
| 12 | -10 | 0.5 | 1.52542 / 55.78 | element 7 |
| 13 | -10 | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.317 | 1.25939E-04 | 3.7023E-07 | 4.19316E-09 | 0 |
| 2 | 0 | -4.19678E-04 | 5.79213E-06 | 4.62633E-08 | 0 |
| 3 | 0.701 | -6.89254E-05 | 2.00496E-06 | 4.12169E-08 | 5.4674E-11 |
| 4 | -0.088 | -4.90879E-04 | -2.10004E-05 | 6.51579E-07 | 3.12615E-09 |
| 5 | -3.208 | 4.04069E-04 | -3.29391E-05 | 2.90967E-06 | -8.9978E-08 |
| 11 | -0.831 | 7.9627E-04 | -2.33898E-05 | 4.28033E-07 | -3.24976E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.54 | mm | 0.0262 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 13.47 | mm | 0.0539 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 25.1 | mm | 0.1 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
