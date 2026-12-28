# Zoom lens, 12 elements, 6.1 to 62.92 mm, f/2.8 to 2.85

- lens: US9188770B2/example-1
- source: US9188770B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.1 to 62.92
- f_number: 2.8 to 2.85
- half_field_deg: 38.06 to 4.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 12 elements and 9 aspheric surfaces. The focal length is 6.1 to 62.92 mm at f/2.8
to 2.85, with a half field of 38.06 to 4.09 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.1 | 2.8 | 38.06 | 0.99 | 27.98 | 1.29 | 2.63 | 6.41 |
| 2 | 18.56 | 2.8 | 13.71 | 15.88 | 11.23 | 5.68 | 4.96 | 4.02 |
| 3 | 62.92 | 2.85 | 4.09 | 31.89 | 2.28 | 4.81 | 9.34 | 2.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.38 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | 34.46 | 4.5 | 1.497 / 81.54 | element 2 |
| 3 | -733.704 | 0.18 | air |  |
| 4 | 30.693 | 2.68 | 1.497 / 81.54 | element 3 |
| 5 | 73.339 | d5 | air |  |
| 6 | -232.961 | 0.4 | 1.883 / 40.76 | element 4 |
| 7 | 9.734 | 4.14 | air |  |
| 8 | -18.836 | 0.5 | 1.74156 / 49.21 | element 5, asphere |
| 9 | 137.632 | 0.1 | air | asphere |
| 10 | 34.325 | 1.71 | 1.94595 / 17.98 | element 6 |
| 11 | -69.795 | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 9.782 | 3 | 1.74156 / 49.21 | element 7, asphere |
| 14 | -123.245 | 0.1 | air | asphere |
| 15 | 12.882 | 2.24 | 1.59282 / 68.63 | element 8 |
| 16 | 36.663 | 0.5 | 1.84666 / 23.78 | element 9 |
| 17 | 7.155 | 1.75 | air |  |
| 18 | 18.641 | 1.96 | 1.58233 / 59.3 | element 10 |
| 19 | -23.188 | d19 | air | asphere |
| 20 | 118.843 | 0.5 | 1.53071 / 55.69 | element 11, asphere |
| 21 | 11.107 | d21 | air | asphere |
| 22 | 80 | 1.69 | 1.53071 / 55.69 | element 12, asphere |
| 23 | -16.169 | d23 | air | asphere |
| 24 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.59 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 3.46605E-05 | -4.20407E-07 | 0 |
| 9 | 0 | -3.63877E-06 | -5.38516E-07 | 0 |
| 13 | 0 | -9.77271E-05 | -3.43776E-07 | -3.7713E-09 |
| 14 | 0 | 7.41385E-05 | -4.92054E-07 | 6.9674E-09 |
| 19 | 0 | 2.32344E-06 | 0 | 0 |
| 20 | 0 | -1.29535E-05 | 0 | 0 |
| 21 | 0 | 5.60767E-05 | 0 | 0 |
| 22 | 0 | -1.597E-04 | 1.4999E-06 | 0 |
| 23 | 0 | -5.51926E-05 | 1.57462E-06 | -1.18405E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 18.56 | mm | 0.0742 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 62.92 | mm | 0.252 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
