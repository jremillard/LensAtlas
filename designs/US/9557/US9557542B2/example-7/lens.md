# Zoom lens, 13 elements, 14.61 to 145.8 mm, f/4.56 to 6.42

- lens: US9557542B2/example-7
- source: US9557542B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 14.61 to 145.8
- f_number: 4.56 to 6.42
- half_field_deg: 41.79 to 4.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 9 aspheric surfaces. The focal length is 14.61 to 145.8 mm at f/4.56
to 6.42, with a half field of 41.79 to 4.22 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 14.61 | 4.56 | 41.7875 | 0.5 | 32.84 | 2 | 27.75 |
| 2 | 26.12 | 5.14 | 23.574 | 0.51 | 14.42 | 14.36 | 23.25 |
| 3 | 46.19 | 6.29 | 13.213 | 8.19 | 6.73 | 26.28 | 21.89 |
| 4 | 82.45 | 6.42 | 7.4235 | 18.21 | 2.13 | 35.59 | 23.99 |
| 5 | 145.8 | 6.42 | 4.2225 | 33.87 | 1.5 | 13.06 | 46.72 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.124 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 58.513 | 3.9 | 1.497 / 81.61 | element 2 |
| 3 | -163.59 | 0.1 | air |  |
| 4 | 46.549 | 2.53 | 1.72916 / 54.68 | element 3 |
| 5 | 183.798 | d5 | air |  |
| 6 | 206.499 | 0.9 | 1.91082 / 35.25 | element 4 |
| 7 | 13.421 | 7.11 | air |  |
| 8 | 370.353 | 0.8 | 1.85135 / 40.1 | element 5, asphere |
| 9 | 22.642 | 0.84 | air | asphere |
| 10 | 54.879 | 2.45 | 1.95906 / 17.47 | element 6 |
| 11 | -42.769 | 0.55 | air |  |
| 12 | -43.169 | 0.8 | 1.8061 / 40.92 | element 7 |
| 13 | -593.147 | d13 | air | asphere |
| 14 | infinity | 1 | air | stop |
| 15 | 13.46 | 3.61 | 1.58313 / 59.38 | element 8, asphere |
| 16 | -84.873 | 3.93 | air | asphere |
| 17 | 59.664 | 1.83 | 1.497 / 81.61 | element 9 |
| 18 | -28.421 | 0.8 | 1.91082 / 35.25 | element 10 |
| 19 | 14.228 | 0.42 | air |  |
| 20 | 14.981 | 3.3 | 1.58313 / 59.38 | element 11, asphere |
| 21 | -20.665 | d21 | air | asphere |
| 22 | 112 | 0.8 | 1.6516 / 58.55 | element 12 |
| 23 | 15.437 | 1.46 | air |  |
| 24 | 19.773 | 3.14 | 1.52542 / 55.78 | element 13, asphere |
| 25 | 70 | d25 | air | asphere |
| 26 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -2.74204E-04 | 1.01592E-06 | -4.56439E-09 |
| 9 | 0 | -2.11236E-04 | 7.19955E-07 | -2.98226E-09 |
| 13 | 0 | -8.01945E-05 | 4.90205E-07 | 0 |
| 15 | -0.897 | 2.86935E-05 | 4.98253E-08 | -1.30933E-10 |
| 16 | 0 | 3.08701E-05 | -1.44923E-07 | 0 |
| 20 | 0 | -4.33016E-05 | -1.4128E-07 | 0 |
| 21 | 0 | 1.98329E-05 | 5.9087E-08 | 0 |
| 24 | 0 | 3.43015E-05 | 1.85565E-07 | 0 |
| 25 | 0 | 2.5686E-05 | 1.74457E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.61 | mm | 0.0584 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.7875 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 26.12 | mm | 0.104 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 46.19 | mm | 0.185 | printed | TABLE-US-00007 or the text next to it |
| f_4 | focal length | position 4 | 82.45 | mm | 0.33 | printed | TABLE-US-00007 or the text next to it |
| f_5 | focal length | position 5 | 145.8 | mm | 0.583 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
