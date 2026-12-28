# Zoom lens, 9 elements, 3.42 to 9.73 mm, f/2.49 to 4.76

- lens: US9291799B2/example-5
- source: US9291799B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.42 to 9.73
- f_number: 2.49 to 4.76
- half_field_deg: 34.8 to 12.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, image pickup apparatus using the
same, and information processing apparatus". It has 9 elements and 9 aspheric surfaces. The focal
length is 3.42 to 9.73 mm at f/2.49 to 4.76, with a half field of 34.8 to 12.92 degrees. The table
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

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 3.42 | 2.49 | 34.805 | 7.21 | 1.86 | 1.27 |
| 2 | 5.71 | 3.5 | 21.595 | 4.09 | 0.93 | 5.32 |
| 3 | 9.73 | 4.76 | 12.92 | 0.75 | 2.5 | 7.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 0.4 | 1.72271 / 55.03 | element 1 |
| 2 | 3.178 | 1.23 | air | asphere |
| 3 | infinity | 4.7 | 1.883 / 40.8 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 8.682 | 0.8 | 1.94595 / 17.98 | element 2 |
| 6 | 12.664 | d6 | air |  |
| 7 | infinity | -0.5 | air | stop |
| 8 | 4.298 | 1.52 | 1.62851 / 59.17 | element 3, asphere |
| 9 | -23.894 | 0.5 | air | asphere |
| 10 | 4.358 | 1.06 | 1.49739 / 81.45 | element 4 |
| 11 | 20.224 | 0.4 | 2.0013 / 26.74 | element 5 |
| 12 | 3.074 | 0.3 | air |  |
| 13 | 5.26 | 1.25 | 1.53367 / 55.82 | element 6, asphere |
| 14 | -11.101 | d14 | air | asphere |
| 15 | 306.869 | 0.4 | 1.53367 / 55.82 | element 7 |
| 16 | 3.817 | 0.21 | air | asphere |
| 17 | 4.974 | 0.78 | 1.63493 / 23.9 | element 8, asphere |
| 18 | 9.063 | d18 | air |  |
| 19 | 11.027 | 0.9 | 1.53367 / 55.82 | element 9, asphere |
| 20 | -14.936 | 0.3 | air | asphere |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.511 | -1.22056E-03 | 5.50708E-05 | -8.77194E-06 | 0 |
| 8 | -1.873 | 1.62197E-03 | 4.50251E-07 | -1.60647E-05 | 1.64748E-06 |
| 9 | -5 | 2.86438E-04 | -1.87756E-05 | -1.15812E-05 | 1.57748E-06 |
| 13 | 0 | 5.61945E-04 | 2.8844E-04 | 0 | 0 |
| 14 | -5 | 1.37995E-03 | 4.52102E-04 | 0 | 0 |
| 16 | 0 | 8.4746E-03 | -1.1498E-03 | 0 | 0 |
| 17 | 0 | 6.65787E-03 | -7.04108E-04 | 0 | 0 |
| 19 | 0 | -4.18702E-03 | 1E-04 | 0 | 0 |
| 20 | 0 | -3E-03 | 4.9957E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.42 | mm | 0.0137 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 5.71 | mm | 0.0228 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 9.73 | mm | 0.0389 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
