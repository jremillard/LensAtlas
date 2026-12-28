# Zoom lens, 12 elements, 4.55 to 174.88 mm, f/3.88 to 6.88

- lens: US9158098B2/example-5
- source: US9158098B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 174.88
- f_number: 3.88 to 6.88
- half_field_deg: 43.05 to 1.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and zoom lens used in
image pickup apparatus". It has 12 elements and 5 aspheric surfaces. The focal length is 4.55 to
174.88 mm at f/3.88 to 6.88, with a half field of 43.05 to 1.35 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d8 | d14 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.88 | 43.05 | 0.41 | 16.73 | 0.8 | 3.13 | 9.05 |
| 2 | 28.21 | 5 | 8 | 19.39 | 6.27 | 13.4 | 4.51 | 4.54 |
| 3 | 174.88 | 6.88 | 1.35 | 28.29 | 0.5 | 6.83 | 29.6 | 1.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.806 | 1 | 1.91082 / 35.25 | element 1 |
| 2 | 36.191 | 0.1 | air |  |
| 3 | 37.061 | 3.19 | 1.497 / 81.54 | element 2 |
| 4 | -498.419 | 0.1 | air |  |
| 5 | 35 | 2.91 | 1.456 / 90.28 | element 3 |
| 6 | 290.553 | 0.1 | air |  |
| 7 | 27.7 | 3 | 1.456 / 90.28 | element 4 |
| 8 | 114.422 | d8 | air |  |
| 9 | -71.57 | 0.4 | 1.883 / 40.76 | element 5 |
| 10 | 7.63 | 1.98 | air |  |
| 11 | -10.161 | 0.45 | 1.74156 / 49.21 | element 6, asphere |
| 12 | 11.909 | 0.69 | air | asphere |
| 13 | 17.463 | 1.5 | 1.94595 / 17.98 | element 7 |
| 14 | -43.852 | d14 | air |  |
| 15 | infinity | 0.66 | air | stop |
| 16 | 6.138 | 2.46 | 1.58313 / 59.46 | element 8, asphere |
| 17 | -96.248 | 0.77 | air | asphere |
| 18 | 20.534 | 0.8 | 1.91082 / 35.25 | element 9 |
| 19 | 4.64 | 2.77 | 1.48749 / 70.23 | element 10 |
| 20 | -14.09 | d20 | air |  |
| 21 | -105.171 | 0.62 | 1.51633 / 64.14 | element 11 |
| 22 | 15.733 | d22 | air |  |
| 23 | 66.048 | 1.55 | 1.4971 / 81.56 | element 12, asphere |
| 24 | -11.578 | d24 | air |  |
| 25 | infinity | 1 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 4.85772E-04 | -1.06983E-06 | -4.38703E-07 | 9.23372E-09 |
| 12 | 0 | 1.96415E-04 | -1.07949E-05 | 0 | 0 |
| 16 | 0 | -3.22634E-04 | -2.20402E-06 | -1.74689E-08 | -5.39377E-09 |
| 17 | 0 | 2.4492E-04 | 0 | 0 | 0 |
| 23 | 0 | -2.72542E-04 | -1.6619E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.05 deg, position 1 | 3.53 | mm | 0.0706 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 28.21 | mm | 0.113 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 174.88 | mm | 0.7 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
