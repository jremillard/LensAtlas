# Zoom lens, 9 elements, 3.35 to 9.55 mm, f/2.46 to 4.76

- lens: US9291799B2/example-7
- source: US9291799B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.35 to 9.55
- f_number: 2.46 to 4.76
- half_field_deg: 35.42 to 13.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, image pickup apparatus using the
same, and information processing apparatus". It has 9 elements and 12 aspheric surfaces. The focal
length is 3.35 to 9.55 mm at f/2.46 to 4.76, with a half field of 35.42 to 13.15 degrees. The table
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
| 1 | 3.35 | 2.46 | 35.425 | 7.52 | 2.14 | 1.5 |
| 2 | 5.66 | 3.48 | 21.815 | 4.14 | 0.98 | 6.04 |
| 3 | 9.55 | 4.76 | 13.155 | 0.55 | 2.18 | 8.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -149.587 | 0.4 | 1.7432 / 49.29 | element 1, asphere |
| 2 | 3.518 | 1.23 | air | asphere |
| 3 | infinity | 4.7 | 1.91082 / 35.25 |  |
| 4 | infinity | 0.5 | air |  |
| 5 | 9.528 | 1.1 | 1.94595 / 17.98 | element 2 |
| 6 | 14.619 | d6 | air |  |
| 7 | infinity | -0.3 | air | stop |
| 8 | 4.199 | 1.47 | 1.4971 / 81.56 | element 3, asphere |
| 9 | -18.863 | 0.29 | air | asphere |
| 10 | 3.792 | 0.75 | 1.497 / 81.54 | element 4 |
| 11 | 5.339 | 0.4 | 1.84666 / 23.78 | element 5 |
| 12 | 3.019 | 0.83 | air |  |
| 13 | 72.066 | 0.73 | 1.51633 / 64.06 | element 6, asphere |
| 14 | -7.065 | d14 | air | asphere |
| 15 | -17.039 | 0.82 | 1.53071 / 55.69 | element 7, asphere |
| 16 | -4.356 | 0.28 | air | asphere |
| 17 | -4.131 | 0.4 | 1.53071 / 55.69 | element 8, asphere |
| 18 | 12.08 | d18 | air | asphere |
| 19 | 15.748 | 1.04 | 1.53071 / 55.69 | element 9, asphere |
| 20 | -8.596 | 0.4 | air | asphere |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.27861E-04 | -2.637E-05 | 0 | 0 |
| 2 | -0.195 | -1.18954E-03 | 6.42509E-05 | -1.77626E-05 | 0 |
| 8 | -5 | 6.48812E-03 | -4.82578E-04 | 2.00255E-06 | 2.42127E-06 |
| 9 | -4.166 | 3.2828E-04 | 2.34135E-04 | -8.13475E-05 | 7.76079E-06 |
| 13 | 0 | 1.56489E-03 | 6.93389E-04 | 0 | 0 |
| 14 | -5 | 7.8478E-04 | 8.29918E-04 | 0 | 0 |
| 15 | 0 | -1.36831E-03 | 1.03344E-03 | 0 | 0 |
| 16 | 0 | 1.25828E-03 | 9.96955E-04 | 0 | 0 |
| 17 | 0 | 2.49605E-03 | -1.4566E-06 | 0 | 0 |
| 18 | 0 | 5.3175E-04 | -3.33403E-04 | 8.25086E-05 | 0 |
| 19 | 0 | -1.04881E-03 | -4.63631E-05 | 3.84133E-05 | 0 |
| 20 | 0 | 5E-04 | 1E-04 | 3.04143E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.35 | mm | 0.0134 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 5.66 | mm | 0.0226 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 9.55 | mm | 0.0382 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
