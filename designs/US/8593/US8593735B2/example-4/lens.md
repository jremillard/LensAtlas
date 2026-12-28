# Zoom lens, 10 elements, 4.5 to 43.2 mm, f/3.05 to 6.58

- lens: US8593735B2/example-4
- source: US8593735B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 43.2
- f_number: 3.05 to 6.58
- half_field_deg: 43.93 to 4.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 4 aspheric surfaces. The focal length
is 4.5 to 43.2 mm at f/3.05 to 6.58, with a half field of 43.93 to 4.95 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 3.05 | 43.93 | 0.25 | 10.07 | 2 | 2.05 | 2.27 |
| 2 | 13.8 | 5.45 | 15.2 | 4.57 | 3.97 | 4.23 | 8.3 | 0.52 |
| 3 | 43.2 | 6.58 | 4.95 | 15.12 | 0.5 | 4.96 | 10.94 | 0.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.028 | 0.7 | 1.84666 / 23.78 | element 1 |
| 2 | 16 | 2.05 | 1.6968 / 55.53 | element 2 |
| 3 | 48.094 | 0.1 | air |  |
| 4 | 16.538 | 1.42 | 1.816 / 46.62 | element 3 |
| 5 | 38.137 | d5 | air |  |
| 6 | 36.169 | 0.3 | 1.883 / 40.76 | element 4 |
| 7 | 4.346 | 2.23 | air |  |
| 8 | -11.6 | 0.3 | 1.883 / 40.76 | element 5 |
| 9 | 30.688 | 0.1 | air |  |
| 10 | 11.304 | 1.49 | 1.92286 / 18.9 | element 6 |
| 11 | -57.355 | d11 | air |  |
| 12 | infinity | -0.2 | air | stop |
| 13 | 3.697 | 1.84 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -16.65 | 0.1 | air | asphere |
| 15 | 7.278 | 1.42 | 2.10223 / 16.77 | element 8 |
| 16 | 3.891 | d16 | air | asphere |
| 17 | -12 | 0.8 | 1.883 / 40.76 | element 9 |
| 18 | -17.664 | d18 | air |  |
| 19 | 187.382 | 1.8 | 1.52542 / 55.78 | element 10 |
| 20 | -8.689 | d20 | air | asphere |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.778 | 8.78697E-04 | -1.49682E-05 | 0 | 0 |
| 14 | 0 | -5.53777E-05 | 0 | 0 | 0 |
| 16 | 0 | 4.10604E-03 | 3.13834E-04 | 9.74974E-05 | 1.16729E-06 |
| 20 | 0 | 7.59847E-04 | 2.7766E-05 | -2.2626E-06 | 3.44022E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 13.8 | mm | 0.0552 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 43.2 | mm | 0.173 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
