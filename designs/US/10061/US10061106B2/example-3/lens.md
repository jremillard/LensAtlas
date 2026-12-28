# Zoom lens, 16 elements, 12.24 to 98 mm, f/4.05 to 4.07

- lens: US10061106B2/example-3
- source: US10061106B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 98
- f_number: 4.05 to 4.07
- half_field_deg: 42.67 to 6.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 16 elements and 9 aspheric surfaces. The focal length is 12.24 to 98 mm at f/4.05 to
4.07, with a half field of 42.67 to 6.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d22 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 12.24 | 4.05 | 42.67 | 0.6 | 35.55 | 2.5 | 7.06 |
| 2 | 34.63 | 4.06 | 17.07 | 19.54 | 12.43 | 10.47 | 17.79 |
| 3 | 98 | 4.07 | 6.125 | 48.81 | 1 | 20.67 | 17.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.452 | 1.7 | 1.85478 / 24.8 | element 1 |
| 2 | 63.292 | 5.6 | 1.497 / 81.61 | element 2 |
| 3 | 1583.445 | 0.15 | air |  |
| 4 | 55.115 | 4.12 | 1.497 / 81.61 | element 3 |
| 5 | 139.913 | d5 | air |  |
| 6 | 200 | 1.8 | 1.7432 / 49.34 | element 4, asphere |
| 7 | 12.405 | 8.3 | air | asphere |
| 8 | -22.883 | 1.2 | 1.497 / 81.61 | element 5 |
| 9 | 436.314 | 3.35 | 1.85478 / 24.8 | element 6 |
| 10 | -24.804 | 1.12 | air |  |
| 11 | -17.331 | 1.2 | 1.7432 / 49.34 | element 7, asphere |
| 12 | -44.808 | d12 | air | asphere |
| 13 | infinity | 1.5 | air | stop |
| 14 | 20.62 | 4.67 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -86.552 | 2.65 | air | asphere |
| 16 | 40.521 | 4.55 | 1.53172 / 48.84 | element 9 |
| 17 | -41.072 | 0.42 | air |  |
| 18 | -276.546 | 1 | 1.90366 / 31.32 | element 10 |
| 19 | 13.736 | 3.98 | 1.497 / 81.61 | element 11 |
| 20 | 43.496 | 1 | air |  |
| 21 | 25.504 | 4.39 | 1.59201 / 67.02 | element 12, asphere |
| 22 | -44.184 | d22 | air | asphere |
| 23 | 202.501 | 1 | 1.883 / 40.8 | element 13 |
| 24 | 12.533 | 2.19 | 1.89286 / 20.36 | element 14 |
| 25 | 18.959 | d25 | air |  |
| 26 | 36.422 | 1 | 1.92286 / 18.9 | element 15 |
| 27 | 31.211 | 6.63 | 1.497 / 81.61 | element 16 |
| 28 | -31.707 | 11.87 | air | asphere |
| 29 | infinity | 4 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -2.48389E-06 | 1.83226E-08 | 0 |
| 7 | 0 | -2.4332E-05 | -6.74192E-08 | -6.41044E-10 |
| 11 | 0 | 1.45067E-05 | -3.77227E-08 | -7.55742E-11 |
| 12 | 0 | -2.50094E-06 | -7.89587E-08 | 0 |
| 14 | 0 | -1.41408E-05 | -7.04451E-09 | -5.75014E-11 |
| 15 | 0 | 1.62138E-05 | 1.81551E-09 | 5.18941E-13 |
| 21 | 0 | -1.22725E-05 | 0 | 0 |
| 22 | 0 | 6.09082E-06 | 0 | 0 |
| 28 | 0 | 7.07861E-06 | -2.35096E-08 | 3.87003E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 98 | mm | 0.392 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
