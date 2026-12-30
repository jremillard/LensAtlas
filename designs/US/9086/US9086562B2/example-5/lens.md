# Zoom lens, 14 elements, 28.84 to 72.75 mm, f/4.12

- lens: US9086562B2/example-5
- source: US9086562B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 72.75
- f_number: 4.12
- half_field_deg: 37.34 to 15.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup unit". It has 14
elements and 7 aspheric surfaces. The focal length is 28.84 to 72.75 mm at f/4.12, with a half field
of 37.34 to 15.87 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d12 | d22 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 4.12 | 37.34 | 1 | 15.119 | 8.134 | 7.994 | 25 |
| 2 | 45.5 | 4.12 | 24.5 | 14.72 | 6.859 | 7.985 | 8.143 | 32.512 |
| 3 | 72.75 | 4.12 | 15.87 | 26.574 | 1.5 | 2 | 14.128 | 46.265 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.504 | 1.8 | 1.85505 / 23.78 | element 1 |
| 2 | 35.768 | 10.116 | 1.59489 / 68.62 | element 2 |
| 3 | 189.942 | d3 | air |  |
| 4 | 49.6 | 0.08 | 1.5529 / 45 | element 3, asphere |
| 5 | 46.448 | 1.2 | 1.7469 / 49.22 | element 4 |
| 6 | 12.397 | 7.119 | air |  |
| 7 | 3632.76 | 0.9 | 1.80932 / 39.64 | element 5 |
| 8 | 54.713 | 0.5 | air |  |
| 9 | 29.575 | 3.329 | 1.85505 / 23.78 | element 6 |
| 10 | -118.037 | 0.832 | air |  |
| 11 | -37.064 | 0.9 | 1.81081 / 40.73 | element 7, asphere |
| 12 | 801.926 | d12 | air |  |
| 13 | 153.826 | 2.38 | 1.59412 / 67.02 | element 8, asphere |
| 14 | -38.249 | 2.5 | air | asphere |
| 15 | infinity | 1.5 | air | stop |
| 16 | 16.616 | 3.246 | 1.59489 / 68.62 | element 9 |
| 17 | 21.658 | 3.805 | air |  |
| 18 | -38.974 | 0.8 | 1.91048 / 31.31 | element 10 |
| 19 | 23.944 | 2.151 | 1.56605 / 60.83 | element 11 |
| 20 | 89.973 | 0.977 | air |  |
| 21 | 30.267 | 5.318 | 1.6998 / 55.46 | element 12, asphere |
| 22 | -20.005 | d22 | air | asphere |
| 23 | 73.702 | 1.5 | 1.65222 / 33.84 | element 13 |
| 24 | 85.267 | 1 | 1.55516 / 71.68 | element 14 |
| 25 | 30.348 | d25 | air | asphere |
| 26 | infinity | 0.8 | 1.51872 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 5.0726E-06 | -2.0642E-08 | 7.2432E-12 | -7.7243E-14 |
| 11 | 0 | 1.2448E-05 | 6.2641E-08 | -4.1464E-10 | 3.7288E-12 |
| 13 | 0 | -2.0141E-05 | -7.4148E-08 | 1.9449E-09 | -1.8742E-11 |
| 14 | 0 | -1.65E-05 | -4.6958E-08 | 1.5115E-09 | -1.5571E-11 |
| 21 | 0 | -3.5243E-05 | 9.4732E-08 | -4.4411E-10 | 9.3763E-13 |
| 22 | 0 | 1.2332E-05 | 1.1967E-08 | 1.2937E-10 | -5.5967E-13 |
| 25 | 0 | -2.2276E-06 | 2.1247E-08 | 3.0216E-11 | -2.0737E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 45.5 | mm | 0.182 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 72.75 | mm | 0.291 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Index: the patent says that the index is at the d line, but 12 of the 13 materials are known
  glasses or plastics that have this index at the e line (546.1 nm), and 1 fits the d line. For
  example, 1.51872 is the glass or plastic with 1.51680 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
