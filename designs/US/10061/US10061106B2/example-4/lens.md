# Zoom lens, 17 elements, 12.24 to 97.97 mm, f/4.08

- lens: US10061106B2/example-4
- source: US10061106B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 97.97
- f_number: 4.08
- half_field_deg: 42.08 to 6.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.24 to 97.97 mm at f/4.08,
with a half field of 42.08 to 6.13 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.24 | 4.08 | 42.075 | 0.6 | 31.47 | 15 | 2.51 | 4.49 |
| 2 | 34.63 | 4.08 | 17.175 | 18.42 | 14.62 | 1.5 | 10.33 | 12.09 |
| 3 | 97.97 | 4.08 | 6.135 | 45.75 | 1 | 1.5 | 18.03 | 12.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.077 | 2.25 | 1.85478 / 24.8 | element 1 |
| 2 | 65.609 | 6.23 | 1.497 / 81.54 | element 2 |
| 3 | 16768.361 | 0.15 | air |  |
| 4 | 51.513 | 4.53 | 1.497 / 81.54 | element 3 |
| 5 | 165.049 | d5 | air |  |
| 6 | 334.432 | 1.5 | 1.88202 / 37.22 | element 4, asphere |
| 7 | 15.107 | 7.6 | air | asphere |
| 8 | -21.495 | 1 | 1.70154 / 41.24 | element 5 |
| 9 | 28.786 | 5.28 | 2.00069 / 25.46 | element 6 |
| 10 | -31.185 | 1.49 | air |  |
| 11 | -19.293 | 1 | 1.883 / 40.76 | element 7 |
| 12 | -34.536 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 26.374 | 3.56 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -350.236 | 4.89 | air | asphere |
| 16 | 36.741 | 3.26 | 1.51633 / 64.14 | element 9 |
| 17 | -105.872 | 0.2 | air |  |
| 18 | 38.172 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 15.485 | 2.59 | 1.497 / 81.54 | element 11 |
| 20 | 25.277 | 1.2 | air |  |
| 21 | 21.663 | 1.1 | 1.74077 / 27.79 | element 12 |
| 22 | 15.717 | 6.6 | 1.497 / 81.54 | element 13 |
| 23 | -42.684 | d23 | air | asphere |
| 24 | -594.788 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 12.705 | 2.5 | 1.8081 / 22.76 | element 15 |
| 26 | 20.412 | d26 | air |  |
| 27 | 48.122 | 8.77 | 1.497 / 81.54 | element 16, asphere |
| 28 | -19.567 | 1 | 1.90366 / 31.32 | element 17 |
| 29 | -25.046 | 13.43 | air |  |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -8.3213E-06 | 1.72264E-07 | -6.40858E-10 | 1.00485E-12 |
| 7 | 0 | -2.542E-05 | 7.57557E-08 | 9.39262E-10 | -2.85886E-12 |
| 14 | 0 | -2.77268E-06 | -2.34731E-08 | 1.89595E-11 | 0 |
| 15 | 0 | 1.36051E-05 | -2.80361E-08 | 1.6828E-11 | 0 |
| 23 | 0 | 1.36523E-05 | 4.37574E-09 | -1.7356E-11 | 0 |
| 27 | 0 | -1.0233E-06 | 1.48818E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 97.97 | mm | 0.392 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
