# Zoom lens, 8 elements, 4.49 to 20.8 mm, f/3.52 to 6.6

- lens: US8953252B2/example-9
- source: US8953252B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.49 to 20.8
- f_number: 3.52 to 6.6
- half_field_deg: 40.34 to 10.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 5 aspheric surfaces. The focal length is 4.49 to 20.8 mm at f/3.52 to
6.6, with a half field of 40.34 to 10.11 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.49 | 3.52 | 40.345 | 0.3 | 10.4 | 3.63 | 3.97 |
| 2 | 12.54 | 5.62 | 16.535 | 5.21 | 3.86 | 11.92 | 2.6 |
| 3 | 34.72 | 6.65 | 6 | 15.46 | 0.1 | 15.33 | 3 |
| 4 | 7.91 | 4.8 | 26.325 | 0.7 | 5.78 | 8.98 | 2.92 |
| 5 | 20.8 | 6.6 | 10.105 | 9.89 | 2.16 | 15.32 | 2.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.541 | 0.7 | 1.68893 / 31.07 | element 1 |
| 2 | 10.3 | 0.1 | air |  |
| 3 | 10.485 | 2.92 | 1.51633 / 64.14 | element 2 |
| 4 | -169.159 | d4 | air |  |
| 5 | -95.893 | 0.29 | 1.788 / 47.37 | element 3 |
| 6 | 5.013 | 1.71 | air |  |
| 7 | 100.387 | 0.6 | 1.53071 / 55.69 | element 4, asphere |
| 8 | 5.919 | 0.1 | air |  |
| 9 | 6.185 | 1.67 | 1.63493 / 23.9 | element 5 |
| 10 | 48.074 | d10 | air | asphere |
| 11 | infinity | 0.2 | air | stop |
| 12 | 3.33 | 1.34 | 1.58313 / 59.38 | element 6, asphere |
| 13 | -14.627 | 0.1 | air |  |
| 14 | 6.917 | 0.7 | 1.63493 / 23.9 | element 7 |
| 15 | 2.732 | d15 | air | asphere |
| 16 | -60.284 | 1.25 | 1.53071 / 55.69 | element 8 |
| 17 | -9.547 | d17 | air | asphere |
| 18 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.4 | air |  |
| 20 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -1.31725E-04 | -4.10376E-06 | 1.0054E-06 |
| 10 | 0 | -6.48304E-04 | 0 | 0 |
| 12 | 0 | -2.41763E-03 | -3.10146E-04 | 0 |
| 15 | 0 | 2.33359E-03 | 0 | 0 |
| 17 | 0 | 6.5629E-04 | -1.2377E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.49 | mm | 0.018 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 12.54 | mm | 0.0502 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 34.72 | mm | 0.139 | printed | TABLE-US-00009 or the text next to it |
| f_4 | focal length | position 4 | 7.91 | mm | 0.0316 | printed | TABLE-US-00009 or the text next to it |
| f_5 | focal length | position 5 | 20.8 | mm | 0.0832 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
