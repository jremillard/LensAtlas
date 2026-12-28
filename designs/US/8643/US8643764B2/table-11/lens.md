# Zoom lens, 10 elements, 6.05 to 23.46 mm, f/1.83 to 3.51

- lens: US8643764B2/table-11
- source: US8643764B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.05 to 23.46
- f_number: 1.83 to 3.51
- half_field_deg: 39.41 to 11.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus using zoom lens". It
has 10 elements and 5 aspheric surfaces. The focal length is 6.05 to 23.46 mm at f/1.83 to 3.51,
with a half field of 39.41 to 11.01 degrees. The table gives 3 positions.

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
| 1 | 6.05 | 1.83 | 39.415 | 30.94 | 4.14 | 4.12 |
| 2 | 11.88 | 2.34 | 21.425 | 10.33 | 9.9 | 5.84 |
| 3 | 23.46 | 3.51 | 11.005 | 1.86 | 28.22 | 3.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.314 | 1.3 | 1.58313 / 59.38 | element 1 |
| 2 | 12.15 | 4.68 | air | asphere |
| 3 | -64.321 | 1.2 | 1.816 / 46.62 | element 2 |
| 4 | 13.543 | 3.2 | air |  |
| 5 | 22.75 | 2.51 | 2.00069 / 25.46 | element 3 |
| 6 | 111.688 | d6 | air |  |
| 7 | infinity | 0.34 | air | stop |
| 8 | 16.371 | 2.09 | 1.7432 / 49.34 | element 4, asphere |
| 9 | -298.832 | 0.1 | air | asphere |
| 10 | 7.995 | 2.66 | 1.734 / 51.47 | element 5 |
| 11 | 15.184 | 0.8 | 1.76182 / 26.52 | element 6 |
| 12 | 5.954 | 2.05 | air |  |
| 13 | -100 | 0.7 | 1.69895 / 30.13 | element 7 |
| 14 | 15.876 | 2.48 | 1.51633 / 64.14 | element 8 |
| 15 | -15.347 | 0.5 | air | asphere |
| 16 | infinity | 0.1 | 1.585 / 30 |  |
| 17 | infinity | d17 | air |  |
| 18 | 18.758 | 2.02 | 1.48749 / 70.23 | element 9 |
| 19 | -478.198 | d19 | air |  |
| 20 | 38.098 | 1.5 | 1.58313 / 59.38 | element 10, asphere |
| 21 | 484.097 | 2.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.739 | 5.40475E-05 | -4.01176E-08 | -2.19141E-09 | -1.10922E-11 |
| 8 | -0.988 | 8.30299E-06 | 8.04417E-07 | 0 | 0 |
| 9 | 0 | 2.97081E-05 | 8.68368E-07 | 0 | 0 |
| 15 | 0 | 2.34582E-05 | -6.75547E-07 | 0 | 0 |
| 20 | 0 | -1.60966E-04 | 2.52705E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05 | mm | 0.0242 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 11.88 | mm | 0.0475 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 23.46 | mm | 0.0938 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
