# Camera lens, 11 elements, 6.29 mm, f/5.6

- lens: US12791833B2/example-2
- source: US12791833B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.29
- f_number: 5.6
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 6.29 mm at f/5.6, with a half field of 36.3
degrees.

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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.5156 | 1 | 1.51633 / 64.14 | element 1 |
| 2 | 5.1659 | 0.25 | air |  |
| 3 | 4.1279 | 1.0002 | 1.51633 / 64.06 | element 2, asphere |
| 4 | 2.2837 | 1.903 | air | asphere |
| 5 | -19.3306 | 1.0098 | 1.43875 / 94.66 | element 3 |
| 6 | 6.9425 | 2.1446 | 1.90525 / 35.04 | element 4 |
| 7 | -22.2642 | 0.1 | air |  |
| 8 | 40.5993 | 1 | 1.59551 / 39.24 | element 5 |
| 9 | 4.6713 | 0.263 | air |  |
| 10 | 7.8846 | 2.1133 | 1.95375 / 32.32 | element 6 |
| 11 | infinity | 0.1001 | air |  |
| 12 | infinity | 0.4191 | air | stop |
| 13 | 15.9567 | 2.3703 | 1.71299 / 53.87 | element 7 |
| 14 | -6.5586 | 0.0999 | air |  |
| 15 | -54.9608 | 0.9999 | 1.89286 / 20.36 | element 8 |
| 16 | 6.6087 | 0.3433 | air |  |
| 17 | 24.7972 | 4.508 | 1.497 / 81.54 | element 9 |
| 18 | -4.034 | 0.7498 | 1.89286 / 20.36 | element 10 |
| 19 | -6.6989 | 0.779 | air |  |
| 20 | 16.1016 | 2.4329 | 1.95906 / 17.47 | element 11 |
| 21 | -60.3974 | 1 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.14 |  |
| 23 | infinity | 3.3876 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | -1.5987212E-18 | -1.6858806E-03 | 1.8019786E-04 | -9.7623796E-06 | -1.8753117E-06 | 2.2582364E-07 | 9.3158281E-09 |
| 4 | -1 | -3.126388E-17 | 6.6026666E-04 | 1.9642132E-04 | 3.8672113E-05 | -9.6943542E-06 | -6.0189559E-07 | 5.9549702E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.6957002E-09 | -3.0409698E-11 | 6.8745736E-12 | 6.3385513E-14 | -1.6466085E-14 | -8.1640098E-17 | 2.3307265E-17 |
| 4 | 4.0553065E-09 | -2.1777701E-10 | -1.5509264E-11 | 4.981115E-13 | 3.5825001E-14 | -6.9478428E-16 | -4.9531964E-17 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 5.9544377E-20 | -1.8042887E-20 | -1.8932964E-23 | 5.8914214E-24 |
| 4 | 5.3940382E-19 | 3.7780891E-20 | -1.7836713E-22 | -1.2237431E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.29 | mm | 0.0252 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.05 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
