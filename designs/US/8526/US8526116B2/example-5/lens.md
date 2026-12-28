# Zoom lens, 11 elements, 4.99 to 47.88 mm, f/3.91 to 6.9

- lens: US8526116B2/example-5
- source: US8526116B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.99 to 47.88
- f_number: 3.91 to 6.9
- half_field_deg: 39.8 to 4.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens with bent optical path and image
pickup apparatus using the same". It has 11 elements and 9 aspheric surfaces. The focal length is
4.99 to 47.88 mm at f/3.91 to 6.9, with a half field of 39.8 to 4.65 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d15 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.99 | 3.91 | 39.795 | 0.5 | 13.85 | 5.21 | 9.48 | 1.26 |
| 2 | 14.45 | 6.09 | 15.02 | 6.93 | 7.45 | 1.51 | 11 | 3.44 |
| 3 | 47.88 | 6.9 | 4.65 | 13.61 | 0.78 | 0.93 | 3.66 | 11.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.017 | 0.6 | 1.91082 / 35.25 | element 1 |
| 2 | 26.036 | 1.3 | air |  |
| 3 | infinity | 12.5 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 34.353 | 2.71 | 1.4971 / 81.56 | element 2, asphere |
| 6 | -16.38 | 0.2 | air | asphere |
| 7 | 13.188 | 2.19 | 1.497 / 81.61 | element 3 |
| 8 | 4859.001 | d8 | air |  |
| 9 | 23.759 | 0.45 | 1.883 / 40.76 | element 4 |
| 10 | 4.417 | 2.23 | air |  |
| 11 | -13.541 | 0.54 | 1.7432 / 49.29 | element 5, asphere |
| 12 | -119.194 | 0.31 | air | asphere |
| 13 | 15.321 | 1.29 | 1.94595 / 17.98 | element 6 |
| 14 | -2927.944 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 6.924 | 3.02 | 1.58313 / 59.38 | element 7, asphere |
| 17 | -181.891 | 1.68 | air | asphere |
| 18 | 57.499 | 0.81 | 1.91082 / 35.25 | element 8 |
| 19 | 5.604 | 2.49 | 1.4971 / 81.56 | element 9 |
| 20 | -8.552 | d20 | air | asphere |
| 21 | -9.659 | 0.4 | 1.883 / 40.76 | element 10 |
| 22 | 207.971 | d22 | air |  |
| 23 | 30 | 1.96 | 1.53071 / 55.69 | element 11, asphere |
| 24 | -12.866 | 0.6 | air | asphere |
| 25 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.21636E-05 | 4.12593E-07 | -2.50862E-09 | -1.75695E-11 |
| 6 | 0 | 4.07273E-06 | 2.6801E-07 | -2.66164E-10 | -2.4567E-11 |
| 11 | 0 | 1.06235E-03 | -1.54699E-04 | 2.15426E-06 | 0 |
| 12 | 0 | 5.36376E-04 | -1.51632E-04 | 2.92988E-06 | 0 |
| 16 | 0 | -1.44787E-04 | 1.0296E-06 | -2.96739E-07 | 4.74654E-09 |
| 17 | 0 | 3.97649E-04 | 4.43858E-06 | -3.76271E-07 | 0 |
| 20 | 0 | 4.89562E-05 | -2.75931E-06 | -8.79122E-08 | 2.63682E-09 |
| 23 | 0 | 2.89414E-05 | 3.60745E-05 | -2.55996E-06 | 6.59659E-10 |
| 24 | 0 | 4.73922E-04 | 1.68428E-04 | -1.28948E-05 | 2.17813E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.99 | mm | 0.02 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 14.45 | mm | 0.0578 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 47.88 | mm | 0.192 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
