# Zoom lens, 7 elements, 4.73 to 26.99 mm, f/3.39 to 6.76

- lens: USRE47204E/example-2
- source: USRE47204E
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.73 to 26.99
- f_number: 3.39 to 6.76
- half_field_deg: 42 to 7.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 6 aspheric surfaces. The focal length is 4.73 to 26.99 mm at
f/3.39 to 6.76, with a half field of 42 to 7.72 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.73 | 3.39 | 42 | 16.56 | 3.5 | 3.16 |
| 2 | 11 | 5.23 | 18.705 | 5.7 | 10.91 | 2.8 |
| 3 | 26.99 | 6.76 | 7.72 | 0.6 | 28.41 | 2.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -379.807 | 0.5 | 1.72916 / 54.68 | element 1 |
| 2 | 6.21 | 1.86 | air |  |
| 3 | 12.036 | 1.87 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 29.757 | d4 | air | asphere |
| 5 | infinity | -0.1 | air | stop |
| 6 | 5.617 | 1.48 | 1.5588 / 62.55 | element 3, asphere |
| 7 | -21.002 | 0.1 | air | asphere |
| 8 | 8.506 | 1.75 | 1.804 / 46.57 | element 4 |
| 9 | -11.593 | 0.4 | 1.6668 / 33.05 | element 5 |
| 10 | 3.618 | d10 | air |  |
| 11 | -83.333 | 1.89 | 1.53071 / 55.69 | element 6 |
| 12 | -9.361 | d12 | air | asphere |
| 13 | -75 | 0.5 | 1.53071 / 55.69 | element 7, asphere |
| 14 | -131.563 | 0.4 | air |  |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.79257E-04 | 1.25179E-05 | 0 | 0 |
| 4 | 0 | -5.372E-04 | 1.54835E-05 | -2.17403E-07 | -3.45431E-09 |
| 6 | 0 | -7.19399E-04 | -3.58883E-05 | 2.19726E-06 | 0 |
| 7 | 0 | 4.15763E-04 | -3.74428E-05 | 3.1929E-06 | 0 |
| 12 | 0 | 3.65546E-04 | -6.06579E-06 | 1.00058E-07 | 0 |
| 13 | 0 | -7.96839E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.73 | mm | 0.0189 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 26.99 | mm | 0.108 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
