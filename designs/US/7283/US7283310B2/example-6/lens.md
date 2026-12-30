# Zoom lens, 10 elements, 8.048 to 38.757 mm, f/2.88 to 4.32

- lens: US7283310B2/example-6
- source: US7283310B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.048 to 38.757
- f_number: 2.88 to 4.32
- half_field_deg: 30.66 to 6.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and imaging system incorporating it".
It has 10 elements and 3 aspheric surfaces. The focal length is 8.048 to 38.757 mm at f/2.88 to
4.32, with a half field of 30.66 to 6.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 8.048 | 2.88 | 30.66 | 0.8 | 18.15 | 8.62 | 3.58 |
| 2 | 17.491 | 3.29 | 14.47 | 10.1 | 6.59 | 9.6 | 6.73 |
| 3 | 38.757 | 4.32 | 6.46 | 18.34 | 1.71 | 19.76 | 4.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.272 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 18.575 | 3.4 | 1.741 / 52.64 | element 2 |
| 3 | 130.489 | d3 | air |  |
| 4 | 57.666 | 0.9 | 1.883 / 40.76 | element 3 |
| 5 | 8.282 | 2.4 | air |  |
| 6 | infinity | 0.85 | 1.883 / 40.76 | element 4 |
| 7 | 15.434 | 0.99 | air |  |
| 8 | 13.647 | 2.3 | 1.92286 / 20.88 | element 5 |
| 9 | 60.518 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 14.164 | 2 | 1.7433 / 49.33 | element 6, asphere |
| 12 | -33.166 | 0.2 | air | asphere |
| 13 | 5.685 | 2.2 | 1.58913 / 61.14 | element 7 |
| 14 | 16.732 | 0.01 | 1.56384 / 60.67 | element 8 |
| 15 | 16.732 | 0.8 | 1.84666 / 23.78 | element 9 |
| 16 | 4.631 | d16 | air |  |
| 17 | 15.194 | 2 | 1.7433 / 49.33 | element 10 |
| 18 | 149.038 | d18 | air | asphere |
| 19 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.6 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 1.826 | -0.000143848 | 3.29825e-07 | 1.52442e-07 |  |
| 12 | 0 | 3.01488e-05 | 8.1503e-07 | 2.16546e-07 |  |
| 18 | 0 | 3.59845e-05 | -1.74722e-05 | 7.23073e-07 | -1.56839e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.048 | mm | 0.0322 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 17.491 | mm | 0.07 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 38.757 | mm | 0.155 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A6 of surface 18 (-1.74722 x 10^-5 as printed) or one of its neighbors is misprinted: rays at the
  edge of the picture scatter over 0.06 to 0.13 mm, in the other examples over 0.005 mm. They would
  meet with A6 near -9 x 10^-6. The printed value stays, because the true digits are not known.
