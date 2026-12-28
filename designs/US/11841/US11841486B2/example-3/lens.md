# Camera lens, 12 elements, 49.549 mm, f/1.03

- lens: US11841486B2/example-3
- source: US11841486B2
- example: Example 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.549
- f_number: 1.03
- half_field_deg: 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements and 2 aspheric surfaces. The focal length is 49.549 mm at f/1.03, with a half field of
15.7 degrees.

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
- Half field: 15.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -138.62827 | 2.4 | 1.54072 / 47.23 | element 1 |
| 2 | 58.55723 | 10.03 | air |  |
| 3 | 75.89616 | 11.8 | 1.59282 / 68.62 | element 2 |
| 4 | -105.01257 | 0.2 | air |  |
| 5 | 45.45982 | 10.8 | 1.59282 / 68.62 | element 3 |
| 6 | 399.21443 | 0.6 | air |  |
| 7 | 44.95362 | 4.32 | 1.95906 / 17.47 | element 4 |
| 8 | 63.84817 | 0.6 | air |  |
| 9 | 36.12697 | 5.27 | 1.788 / 47.52 | element 5 |
| 10 | 60.177 | 1.8 | 1.89286 / 20.36 | element 6 |
| 11 | 31.65635 | 4.565 | air |  |
| 12 | 177.12407 | 1.52 | 1.80809 / 22.76 | element 7 |
| 13 | 27.86122 | 6.406 | air |  |
| 14 | infinity | 11.466 | air | stop |
| 15 | -14.64464 | 2.55 | 1.68863 / 31.2 | element 8, asphere |
| 16 | -18.73058 | 0.2 | air | asphere |
| 17 | 49.66071 | 6.45 | 1.883 / 39.22 | element 9 |
| 18 | -32.522 | 1.21 | 1.69895 / 30.05 | element 10 |
| 19 | 32.522 | 0.82 | air |  |
| 20 | 42.22428 | 8.8 | 1.883 / 39.22 | element 11 |
| 21 | -28.754 | 1.21 | 1.62005 / 36.35 | element 12 |
| 22 | -178.14293 | 14.401 | air |  |
| 23 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 15 | 0 | 5.0823068E-05 | 5.6696216E-06 | -1.1665918E-06 | 2.3011235E-07 | -8.5462646E-09 | -3.987199E-09 | 5.8946218E-10 |
| 16 | 0 | 3.9661172E-05 | 7.3155985E-06 | -1.924187E-06 | 2.0632606E-07 | 2.7709406E-08 | -6.9926396E-09 | -2.2702122E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 15 | 6.8551648E-12 | -7.4371184E-12 | 3.9451971E-13 | 3.7621265E-14 | -4.2785117E-15 | -2.5668735E-17 | 1.8252095E-17 |
| 16 | 9.8429055E-11 | -3.5432557E-12 | -7.7218349E-13 | 4.3918443E-14 | 3.5209637E-15 | -2.5005394E-16 | -8.7077803E-18 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 15 | -4.3536351E-19 | -2.9072588E-20 | 1.1528202E-21 |
| 16 | 7.1579377E-19 | 9.0040531E-21 | -8.3059544E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.549 | mm | 0.198 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
