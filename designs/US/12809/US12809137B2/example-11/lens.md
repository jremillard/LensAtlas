# Zoom lens, 11 elements, 12.21 to 23.68 mm, f/5.16 to 6.93

- lens: US12809137B2/example-11
- source: US12809137B2
- example: Example 11, TABLE-US-00031 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.21 to 23.68
- f_number: 5.16 to 6.93
- half_field_deg: 54.3 to 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 11 elements and 7 aspheric surfaces. The focal length is 12.21 to 23.68
mm at f/5.16 to 6.93, with a half field of 54.3 to 30.3 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 12.21 | 5.16 | 54.3 | 18.61 | 1.23 | 4.88 | 18.88 |
| 2 | 17.27 | 5.87 | 39.7 | 7.76 | 2.88 | 6.04 | 19.81 |
| 3 | 23.68 | 6.93 | 30.3 | 1.39 | 4.54 | 12.93 | 16.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.8432 | 0.9998 | 1.48749 / 70.24 | element 1 |
| 2 | 12.4999 | 4.7588 | air |  |
| 3 | 60.3447 | 1.5025 | 1.53409 / 55.87 | element 2, asphere |
| 4 | 9.5469 | 6.0342 | air | asphere |
| 5 | 55.7358 | 2.7498 | 1.66121 / 20.35 | element 3, asphere |
| 6 | 168.6312 | d6 | air | asphere |
| 7 | 339.9584 | 2.0002 | 1.53409 / 55.87 | element 4, asphere |
| 8 | -17.7508 | 7.8068 | air | asphere |
| 9 | infinity | 0.7416 | air | stop |
| 10 | 9.9305 | 2.7307 | 1.43875 / 94.66 | element 5 |
| 11 | -9.9354 | 0.4918 | 1.883 / 39.22 | element 6 |
| 12 | 33.621 | 1.4243 | air |  |
| 13 | 30.9337 | 2.7498 | 1.60342 / 38.03 | element 7 |
| 14 | -10.0997 | 0.0498 | air |  |
| 15 | 56.6205 | 2.5585 | 1.52841 / 76.45 | element 8 |
| 16 | -7.6603 | 0.5002 | 1.72916 / 54.68 | element 9 |
| 17 | -32.3471 | d17 | air | asphere |
| 18 | -104.2153 | 0.4932 | 1.77535 / 50.31 | element 10 |
| 19 | 13.689 | d19 | air |  |
| 20 | -21.877 | 1.7502 | 1.48749 / 70.24 | element 11 |
| 21 | -16.5444 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.587709E-04 | -1.1277355E-06 | 3.6422008E-09 | 0 |
| 4 | 0 | 6.6891819E-05 | -5.034998E-07 | -1.2516224E-08 | -1.1669958E-10 |
| 5 | 0 | -2.4561559E-04 | -9.7111551E-07 | -7.9864755E-09 | 1.2245401E-10 |
| 6 | 0 | -2.4428915E-04 | -1.0468202E-06 | 1.5049568E-08 | -5.25997E-11 |
| 7 | 0 | -1.4300874E-04 | -1.258388E-07 | -3.8842063E-09 | -4.8701887E-10 |
| 8 | 0 | -1.1721099E-04 | -1.4729359E-07 | 3.6461431E-08 | -1.7166805E-09 |
| 17 | 0 | 1.2895451E-04 | 2.9329475E-07 | -7.2870323E-09 | 1.9541E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.21 | mm | 0.0488 | printed | TABLE-US-00031 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.88 | mm | 0.0755 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 17.27 | mm | 0.0691 | printed | TABLE-US-00031 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.81 | mm | 0.0792 | printed | TABLE-US-00031 or the text next to it |
| f_3 | focal length | position 3 | 23.68 | mm | 0.0947 | printed | TABLE-US-00031 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.46 | mm | 0.0658 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
