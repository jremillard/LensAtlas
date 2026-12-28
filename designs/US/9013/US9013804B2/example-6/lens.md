# Zoom lens, 5 elements, 6.98 to 17.46 mm, f/3.78 to 5.36

- lens: US9013804B2/example-6
- source: US9013804B2
- example: Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.98 to 17.46
- f_number: 3.78 to 5.36
- half_field_deg: 32.65 to 13.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 5
elements and 8 aspheric surfaces. The focal length is 6.98 to 17.46 mm at f/3.78 to 5.36, with a
half field of 32.65 to 13.18 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 6.98 | 3.78 | 32.645 | 18.93 | 7.15 |
| 2 | 17.46 | 5.36 | 13.18 | 2.14 | 16.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 243.8096 | 1.5 | 1.53389 / 56 | element 1, asphere |
| 2 | 5.6005 | 2.6 | air | asphere |
| 3 | 13.8868 | 2.2 | 1.63355 / 23.6 | element 2 |
| 4 | 27.4239 | d4 | air | asphere |
| 5 | infinity | 0.63 | air | stop |
| 6 | 6.019 | 1.92 | 1.53389 / 56 | element 3, asphere |
| 7 | -14.4817 | 0.15 | air |  |
| 8 | 49.1312 | 1.16 | 1.63355 / 23.6 | element 4, asphere |
| 9 | 7.3371 | 3.2 | air | asphere |
| 10 | -7.6769 | 1.32 | 1.53389 / 56 | element 5, asphere |
| 11 | -5.6819 | d11 | air | asphere |
| 12 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 13 | infinity | 5.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.2887989 | 1.628794E-03 | -4.745296E-05 | 1.1755249E-04 | 1.9422153E-05 | -1.5516605E-05 | -1.4754109E-06 | 7.9623258E-07 |
| 2 | -0.0108931 | -5.8999567E-04 | 2.6010706E-03 | -1.1308833E-03 | 4.0680354E-04 | -6.8565948E-05 | -2.38781E-06 | 6.394233E-07 |
| 4 | -0.8212634 | 5.1911616E-04 | -1.153769E-03 | 4.6962356E-04 | -1.2827259E-04 | 2.5428959E-06 | 3.9792304E-06 | -1.538052E-07 |
| 6 | -5.7572781 | -8.5849468E-04 | 4.2567912E-03 | -1.2529886E-03 | 2.8294683E-04 | 3.5036201E-05 | -8.8645669E-06 | -1.2323461E-05 |
| 8 | 7.7647374 | 1.767563E-03 | -1.2252367E-03 | 9.3016346E-04 | -4.1727373E-04 | -1.2996952E-04 | 1.4570534E-05 | 3.7439221E-05 |
| 9 | -1.9824323 | 1.6312593E-03 | 1.2272709E-03 | 3.6569146E-04 | -5.0219724E-04 | -4.6808797E-05 | 2.6032284E-05 | 1.9773236E-05 |
| 10 | -1.8351873 | 7.3299276E-04 | -7.6002029E-05 | -4.7375648E-04 | -1.9964059E-05 | -2.650441E-05 | -1.3389795E-05 | -1.0839105E-06 |
| 11 | -2.9979701 | 3.7594895E-04 | -1.4980151E-03 | -1.4525148E-04 | -1.9799251E-05 | -2.6742588E-05 | -3.0518227E-06 | 1.8157633E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 1.6250531E-08 | -1.9647187E-08 | 1.3596803E-09 |
| 2 | 7.1888402E-08 | 1.873258E-08 | -4.4628017E-09 |
| 4 | -4.7246403E-08 | -1.0819779E-08 | 1.8995465E-09 |
| 6 | 2.9063265E-06 | 0 | 0 |
| 8 | -7.6387882E-06 | 0 | 0 |
| 9 | -2.522005E-06 | 0 | 0 |
| 10 | 5.1067078E-06 | 0 | 0 |
| 11 | 1.3713245E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.98 | mm | 0.0279 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 17.46 | mm | 0.0698 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
