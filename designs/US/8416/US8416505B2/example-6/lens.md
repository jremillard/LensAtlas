# Zoom lens, 11 elements, 4.55 to 140 mm, f/2.78 to 7

- lens: US8416505B2/example-6
- source: US8416505B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 140
- f_number: 2.78 to 7
- half_field_deg: 40.91 to 1.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 5 aspheric surfaces. The focal length is 4.55 to 140 mm at f/2.78 to
7, with a half field of 40.91 to 1.54 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 2.78 | 40.915 | 0.4 | 23.46 | 5.62 | 1.54 | 2.68 | 0.49 |
| 2 | 23 | 4.6 | 8.865 | 17.55 | 8.41 | 9.45 | 6.61 | 1.77 | 0.53 |
| 3 | 140 | 7 | 1.545 | 32.05 | 0.9 | 8.8 | 15.93 | 0.8 | 0.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.206 | 1 | 1.883 / 40.76 | element 1 |
| 2 | 25.345 | 4.07 | 1.437 / 95.1 | element 2 |
| 3 | -485.8 | 0.15 | air |  |
| 4 | 24.539 | 3.33 | 1.497 / 81.54 | element 3 |
| 5 | 230.426 | d5 | air |  |
| 6 | 250 | 0.4 | 1.883 / 40.76 | element 4 |
| 7 | 7.782 | 3.56 | air |  |
| 8 | -11.908 | 0.45 | 1.6779 / 54.89 | element 5, asphere |
| 9 | 23.948 | 0.25 | air | asphere |
| 10 | 17.898 | 1.77 | 1.94595 / 17.98 | element 6 |
| 11 | -361.806 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 7.323 | 2.12 | 1.55332 / 71.68 | element 7, asphere |
| 14 | -32.96 | 1.27 | air | asphere |
| 15 | 28.799 | 0.92 | 1.90366 / 31.32 | element 8 |
| 16 | 5.744 | 2.57 | 1.51742 / 52.43 | element 9 |
| 17 | -11.326 | d17 | air |  |
| 18 | -33.381 | 0.4 | 1.59201 / 67.02 | element 10 |
| 19 | 6.761 | d19 | air |  |
| 20 | 54.355 | 2.73 | 1.58913 / 61.15 | element 11 |
| 21 | -7.762 | d21 | air | asphere |
| 22 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.36479E-04 | 3.73634E-06 | -6.40571E-09 |
| 9 | 0 | -1.0855E-04 | 5.62375E-06 | 0 |
| 13 | 0 | -1.88539E-04 | 1.11154E-06 | 0 |
| 14 | 0 | 3.56276E-04 | 1.24325E-06 | 0 |
| 21 | 0 | 1.05E-03 | -1.78207E-05 | 2.43867E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 23 | mm | 0.092 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
