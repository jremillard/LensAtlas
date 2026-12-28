# Zoom lens, 16 elements, 18.38 to 102.92 mm, f/4.08 to 5.77

- lens: US9507169B2/example-1
- source: US9507169B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.38 to 102.92
- f_number: 4.08 to 5.77
- half_field_deg: 39.04 to 7.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 16
elements and 5 aspheric surfaces. The focal length is 18.38 to 102.92 mm at f/4.08 to 5.77, with a
half field of 39.04 to 7.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.38 | 4.08 | 39.04 | 1 | 14.933 | 2.762 | 7.959 | 12.514 |
| 2 | 43.53 | 5.35 | 17.51 | 13.345 | 5.901 | 3.967 | 6.754 | 22.932 |
| 3 | 102.92 | 5.77 | 7.5 | 26.894 | 1.5 | 1.995 | 8.726 | 33.258 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.624 | 1.5 | 1.9229 / 20.88 | element 1 |
| 2 | 47.533 | 4.392 | 1.6968 / 55.46 | element 2 |
| 3 | 762.099 | 0.2 | air |  |
| 4 | 39.569 | 3.581 | 1.497 / 81.61 | element 3 |
| 5 | 189.703 | d5 | air |  |
| 6 | 75.508 | 0.2 | 1.5146 / 49.96 | element 4, asphere |
| 7 | 75.209 | 0.7 | 1.883 / 40.81 | element 5 |
| 8 | 12.22 | 4.142 | air |  |
| 9 | -31.855 | 0.7 | 1.8348 / 42.72 | element 6 |
| 10 | 23.848 | 0.2 | air |  |
| 11 | 18.883 | 3.929 | 1.8467 / 23.78 | element 7 |
| 12 | -25.087 | 1.112 | air |  |
| 13 | -16.264 | 0.7 | 1.883 / 40.81 | element 8 |
| 14 | -52.982 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 12.902 | 5.706 | 1.4875 / 70.44 | element 9 |
| 17 | -13.048 | 0.7 | 1.9108 / 35.25 | element 10 |
| 18 | 254.391 | 0.5 | air |  |
| 19 | 31.252 | 2.135 | 1.5533 / 71.68 | element 11, asphere |
| 20 | -63.334 | 0.815 | air | asphere |
| 21 | 42.506 | 4.737 | 1.592 / 67.02 | element 12, asphere |
| 22 | -15.482 | d22 | air | asphere |
| 23 | 54.729 | 2.173 | 1.8061 / 33.27 | element 13 |
| 24 | -29.764 | 0.7 | 1.6968 / 55.46 | element 14 |
| 25 | 14.91 | d25 | air |  |
| 26 | -13.675 | 0.7 | 1.9108 / 35.25 | element 15 |
| 27 | -26.3 | 0.358 | air |  |
| 28 | 45.202 | 1.95 | 1.4875 / 70.44 | element 16 |
| 29 | infinity | d29 | air |  |
| 30 | infinity | 2 | 1.5168 / 64.2 |  |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -9.9255E-06 | -5.5707E-08 | 1.1972E-09 | -4.1409E-12 |
| 19 | 0 | -7.1459E-06 | -4.0032E-07 | 2.1295E-08 | -1.661E-10 |
| 20 | 0 | 3.1391E-05 | -8.3685E-07 | 3.2005E-08 | -2.5109E-10 |
| 21 | 0 | -9.4262E-05 | -9.418E-08 | 5.847E-10 | 1.5646E-10 |
| 22 | 0 | 4.0097E-05 | 3.7533E-07 | -1.1299E-08 | 2.5018E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.38 | mm | 0.0735 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 43.53 | mm | 0.174 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 102.92 | mm | 0.412 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
