# Zoom lens, 8 elements, 3.49 to 9.95 mm, f/2.36 to 4.53

- lens: US9291799B2/example-11
- source: US9291799B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.49 to 9.95
- f_number: 2.36 to 4.53
- half_field_deg: 34.8 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, image pickup apparatus using the
same, and information processing apparatus". It has 8 elements and 10 aspheric surfaces. The focal
length is 3.49 to 9.95 mm at f/2.36 to 4.53, with a half field of 34.8 to 12.4 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 3.49 | 2.36 | 34.795 | 6.94 | 1.43 | 1.63 |
| 2 | 5.85 | 3.3 | 20.86 | 3.89 | 1.16 | 4.95 |
| 3 | 9.95 | 4.53 | 12.405 | 0.75 | 2.51 | 6.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -176.066 | 0.5 | 1.72916 / 54.68 | element 1 |
| 2 | 3.728 | 1.02 | air | asphere |
| 3 | infinity | 4.9 | 1.883 / 40.8 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 6.817 | 0.8 | 1.94595 / 17.98 | element 2 |
| 6 | 8.254 | d6 | air |  |
| 7 | infinity | -0.5 | air | stop |
| 8 | 4.518 | 1.31 | 1.53367 / 55.82 | element 3, asphere |
| 9 | -19.193 | 0.17 | air | asphere |
| 10 | 6.167 | 1.66 | 1.53367 / 55.82 | element 4, asphere |
| 11 | -9.026 | 0.12 | air | asphere |
| 12 | 104.406 | 0.4 | 1.63493 / 23.9 | element 5, asphere |
| 13 | 3.032 | 0.61 | air | asphere |
| 14 | 8.843 | 0.56 | 1.53367 / 55.82 | element 6, asphere |
| 15 | -29.045 | d15 | air | asphere |
| 16 | -62.855 | 0.4 | 1.53367 / 55.82 | element 7 |
| 17 | 5.104 | d17 | air |  |
| 18 | -24.926 | 0.91 | 1.63493 / 23.9 | element 8 |
| 19 | -4.361 | 0.95 | air | asphere |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.88 | 9.35994E-04 | 3.10895E-05 | 2.28289E-06 |
| 8 | -3.521 | 3.46267E-03 | -1.47971E-05 | 0 |
| 9 | 3.63 | 3.11008E-03 | 6.74965E-05 | 0 |
| 10 | 0 | 2.22297E-03 | -6.71249E-05 | 0 |
| 11 | 0 | -1.72406E-03 | 4.12793E-05 | 0 |
| 12 | 0 | -4.64416E-03 | -4.53966E-05 | 0 |
| 13 | 0 | 3.71342E-03 | 1.58295E-05 | 0 |
| 14 | 0 | 1.13143E-02 | -2.00133E-05 | 0 |
| 15 | -2.075 | 7.54284E-03 | 2.61835E-05 | 0 |
| 19 | -5 | -1.17158E-03 | 9.60978E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.49 | mm | 0.014 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 5.85 | mm | 0.0234 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 9.95 | mm | 0.0398 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
