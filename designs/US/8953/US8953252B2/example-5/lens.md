# Zoom lens, 7 elements, 4.7 to 20.76 mm, f/3.26 to 5.79

- lens: US8953252B2/example-5
- source: US8953252B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.7 to 20.76
- f_number: 3.26 to 5.79
- half_field_deg: 37.87 to 9.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 7 elements and 6 aspheric surfaces. The focal length is 4.7 to 20.76 mm at f/3.26 to
5.79, with a half field of 37.87 to 9.74 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 3.26 | 37.87 | 0.3 | 11.07 | 2.03 | 3.62 |
| 2 | 12.38 | 5.39 | 16.625 | 5.27 | 5.35 | 10.37 | 1 |
| 3 | 34.83 | 6.4 | 5.97 | 16.91 | 0.1 | 13.02 | 3 |
| 4 | 7.95 | 4.53 | 26.135 | 1.31 | 7.73 | 7.73 | 1.43 |
| 5 | 20.76 | 5.79 | 9.745 | 12.09 | 2.7 | 11.22 | 2.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.423 | 0.7 | 1.63493 / 23.9 | element 1 |
| 2 | 14.552 | 0.5 | air |  |
| 3 | 19.178 | 2.52 | 1.53071 / 55.69 | element 2 |
| 4 | -30.056 | d4 | air | asphere |
| 5 | -27.812 | 0.29 | 1.816 / 46.62 | element 3 |
| 6 | 5.063 | 0.35 | air |  |
| 7 | 5.199 | 1.67 | 1.63493 / 23.9 | element 4, asphere |
| 8 | 10.66 | d8 | air | asphere |
| 9 | infinity | 0.2 | air | stop |
| 10 | 3.23 | 1.64 | 1.7432 / 49.34 | element 5, asphere |
| 11 | -57.125 | 0.1 | air |  |
| 12 | 7.462 | 0.7 | 1.63493 / 23.9 | element 6 |
| 13 | 2.243 | d13 | air | asphere |
| 14 | 101.025 | 1.25 | 1.53071 / 55.69 | element 7 |
| 15 | -9.547 | d15 | air | asphere |
| 16 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.4 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 2.98855E-06 | 0 |
| 7 | 0 | -6.98711E-04 | 0 |
| 8 | 0 | -1.0944E-03 | 0 |
| 10 | 0 | -2.27388E-03 | -2.85343E-04 |
| 13 | 0 | 2.30922E-03 | 0 |
| 15 | 0 | 1.67799E-04 | -2.56969E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 12.38 | mm | 0.0495 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 34.83 | mm | 0.139 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 7.95 | mm | 0.0318 | printed | TABLE-US-00005 or the text next to it |
| f_5 | focal length | position 5 | 20.76 | mm | 0.083 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
