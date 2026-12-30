# Zoom lens, 13 elements, 28.84 to 72.75 mm, f/4.12

- lens: US9086562B2/example-6
- source: US9086562B2
- example: Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 72.75
- f_number: 4.12
- half_field_deg: 38.38 to 15.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup unit". It has 13
elements and 7 aspheric surfaces. The focal length is 28.84 to 72.75 mm at f/4.12, with a half field
of 38.38 to 15.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d12 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 4.12 | 38.38 | 1.2 | 14.49 | 7.578 | 4.267 | 25.086 |
| 2 | 46 | 4.12 | 24.13 | 9.989 | 8.026 | 4.907 | 6.939 | 34.384 |
| 3 | 72.75 | 4.12 | 15.8 | 14.305 | 1.5 | 2 | 9.845 | 51.941 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.281 | 1.8 | 1.85505 / 23.78 | element 1 |
| 2 | 27.888 | 11.5 | 1.59489 / 68.62 | element 2 |
| 3 | 260.211 | d3 | air |  |
| 4 | -3219.046 | 0.08 | 1.5529 / 45 | element 3, asphere |
| 5 | -61635.696 | 1.2 | 1.7469 / 49.22 | element 4 |
| 6 | 12.797 | 5.397 | air |  |
| 7 | 57.197 | 0.9 | 1.80932 / 39.64 | element 5 |
| 8 | 28.006 | 2.103 | air |  |
| 9 | 41.176 | 3.468 | 1.85505 / 23.78 | element 6 |
| 10 | -49.452 | 0.329 | air |  |
| 11 | -33.398 | 0.9 | 1.81081 / 40.73 | element 7, asphere |
| 12 | -156.144 | d12 | air |  |
| 13 | 185.038 | 2.384 | 1.59412 / 67.02 | element 8, asphere |
| 14 | -40.649 | 2.5 | air | asphere |
| 15 | infinity | 1.5 | air | stop |
| 16 | 20.649 | 2.323 | 1.59489 / 68.62 | element 9 |
| 17 | 52.032 | 2.89 | air |  |
| 18 | -119.316 | 1.735 | 1.91048 / 31.31 | element 10 |
| 19 | 16.855 | 3.788 | 1.56605 / 60.83 | element 11 |
| 20 | -225.547 | 5.913 | air |  |
| 21 | 43.004 | 5.067 | 1.6998 / 55.46 | element 12, asphere |
| 22 | -26.269 | d22 | air | asphere |
| 23 | 524.309 | 0.8 | 1.59412 / 67.02 | element 13 |
| 24 | 25.353 | d24 | air | asphere |
| 25 | infinity | 0.8 | 1.51872 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 6.8108E-06 | -5.7195E-08 | 1.8479E-10 | -2.5225E-13 |
| 11 | 0 | 2.1365E-05 | 6.9001E-08 | -1.6842E-10 | 3.645E-12 |
| 13 | 0 | -8.1564E-06 | -5.5404E-08 | 2.1681E-10 | -3.8413E-12 |
| 14 | 0 | -4.1785E-06 | -6.961E-08 | 2.5169E-10 | -3.0975E-12 |
| 21 | 0 | -9.7456E-06 | 2.5936E-08 | 1.2365E-11 | -1.3988E-12 |
| 22 | 0 | 1.4533E-05 | -1.7531E-08 | 2.3724E-10 | -2.1936E-12 |
| 24 | 0 | -4.5516E-06 | 8.1942E-09 | 1.2006E-10 | -1.0893E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 46 | mm | 0.184 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 72.75 | mm | 0.291 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Index: the patent says that the index is at the d line, but 10 of the 11 materials are known
  glasses or plastics that have this index at the e line (546.1 nm), and 1 fits the d line. For
  example, 1.51872 is the glass or plastic with 1.51680 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
