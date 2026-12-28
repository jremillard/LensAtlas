# Zoom lens, 9 elements, 6.05 to 23.45 mm, f/1.83 to 3.35

- lens: US8643764B2/table-15
- source: US8643764B2
- example: Table 15, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.05 to 23.45
- f_number: 1.83 to 3.35
- half_field_deg: 39.36 to 11.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus using zoom lens". It
has 9 elements and 5 aspheric surfaces. The focal length is 6.05 to 23.45 mm at f/1.83 to 3.35, with
a half field of 39.36 to 11.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 6.05 | 1.83 | 39.36 | 32.62 | 4.05 | 8 |
| 2 | 11.88 | 2.29 | 21.725 | 11.03 | 9.74 | 9.37 |
| 3 | 23.45 | 3.35 | 11.17 | 2.22 | 27.42 | 6.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.112 | 1.3 | 1.58313 / 59.38 | element 1 |
| 2 | 12.368 | 3.95 | air | asphere |
| 3 | 286.673 | 1.2 | 1.816 / 46.62 | element 2 |
| 4 | 12.508 | 3.05 | air |  |
| 5 | 18.86 | 2.54 | 2.00069 / 25.46 | element 3 |
| 6 | 49.543 | d6 | air |  |
| 7 | infinity | 0.34 | air | stop |
| 8 | 14.246 | 2.08 | 1.7432 / 49.34 | element 4, asphere |
| 9 | 110.904 | 0.1 | air | asphere |
| 10 | 8.707 | 2.65 | 1.734 / 51.47 | element 5 |
| 11 | 20.338 | 0.8 | 1.76182 / 26.52 | element 6 |
| 12 | 6.41 | 2.05 | air |  |
| 13 | -100 | 0.7 | 1.69895 / 30.13 | element 7 |
| 14 | 27.183 | 2.47 | 1.51633 / 64.14 | element 8 |
| 15 | -13.747 | 0.5 | air | asphere |
| 16 | infinity | 0.1 | 1.59 / 30 |  |
| 17 | infinity | d17 | air |  |
| 18 | 18.255 | 2.02 | 1.48749 / 70.23 | element 9, asphere |
| 19 | -964.851 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.932 | 5.68534E-05 | 1.77166E-07 | -5.32735E-09 | 1.25988E-11 |
| 8 | -0.653 | 3.98657E-05 | 1.08666E-06 | 0 | 0 |
| 9 | 0 | 8.14027E-05 | 1.1174E-06 | 0 | 0 |
| 15 | 0 | 1.52141E-05 | -7.78466E-07 | 0 | 0 |
| 18 | 0 | -1.29499E-05 | 2.77388E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05 | mm | 0.0242 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 11.88 | mm | 0.0475 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 23.45 | mm | 0.0938 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
