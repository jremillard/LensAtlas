# Wide-angle lens, 10 elements, 2.43 mm, f/2.3

- lens: US10126534B2/example-1
- source: US10126534B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.43
- f_number: 2.3
- half_field_deg: 55.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It
has 10 elements and 6 aspheric surfaces. The focal length is 2.43 mm at f/2.3, with a half field of
55.9 degrees.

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
- Half field: 55.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.31915 | 1.014 | 1.8 / 29.84 | element 1 |
| 2 | 3.43524 | 1.021 | air |  |
| 3 | 25.24978 | 0.563 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 3.82209 | 2.704 | air | asphere |
| 5 | -10.25368 | 1.012 | 1.59282 / 68.62 | element 3 |
| 6 | 4.58845 | 0.21 | air |  |
| 7 | 5.36646 | 2.254 | 1.883 / 40.76 | element 4 |
| 8 | -8.53492 | 2.27 | air |  |
| 9 | infinity | 0.225 | air | stop |
| 10 | 10.97865 | 0.916 | 1.53112 / 55.3 | element 5, asphere |
| 11 | -5.47894 | 0.225 | air | asphere |
| 12 | -8.03099 | 0.563 | 1.7859 / 44.2 | element 6 |
| 13 | 3.84304 | 2.126 | 1.497 / 81.54 | element 7 |
| 14 | -4.84976 | 0.225 | air |  |
| 15 | 6.43949 | 2.065 | 1.53112 / 55.3 | element 8, asphere |
| 16 | -3.92986 | 0.225 | air | asphere |
| 17 | -5.32161 | 0.563 | 1.8 / 29.84 | element 9 |
| 18 | 5.28788 | 2.451 | 1.497 / 81.54 | element 10 |
| 19 | -5.60671 | 3.023 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -7.0382068E-18 | 6.1765716E-02 | -2.0476378E-02 | -3.6519374E-03 | 3.1888905E-03 | 3.281921E-05 | -2.9161972E-04 |
| 4 | -5.3860663 | 1.2512899E-03 | 7.0338531E-02 | -3.0487073E-03 | -1.7029685E-02 | 4.3068658E-03 | 2.987134E-03 | -1.4216292E-03 |
| 10 | 0 | -3.5177231E-17 | -8.3851595E-03 | -5.0920775E-03 | 4.3764741E-03 | -5.0265478E-03 | 1.2901144E-03 | 1.7460366E-03 |
| 11 | 0 | -2.7632266E-17 | -1.0809975E-02 | 1.5256061E-03 | -5.2126009E-03 | 1.3276128E-03 | 4.3651101E-03 | -5.5600472E-03 |
| 15 | 0 | 0 | -4.192797E-03 | 1.5708422E-03 | 2.5589142E-04 | -1.9833597E-03 | 1.4164491E-03 | -2.2630085E-04 |
| 16 | 0 | 1.7062371E-17 | 2.3965961E-03 | -2.0383009E-03 | 5.3798824E-03 | -5.3673251E-03 | 1.8444177E-03 | 4.2530995E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | 1.7530083E-05 | 1.4865165E-05 | -2.2030589E-06 |
| 4 | -8.7630654E-05 | 1.1415871E-04 | -1.3417545E-05 |
| 10 | -2.5098175E-03 | 1.3113798E-03 | -3.1087869E-04 |
| 11 | 2.1673942E-03 | -5.7076089E-05 | -1.2088863E-04 |
| 15 | -1.5924379E-04 | 7.6343519E-05 | -9.76918E-06 |
| 16 | -5.3836422E-04 | 1.5923857E-04 | -1.6377765E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.43 | mm | 0.00972 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
