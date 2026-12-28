# Zoom lens, 13 elements, 2.341 to 63.214 mm, f/1.89 to 3.48

- lens: US8441557B2/embodiment-1
- source: US8441557B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.341 to 63.214
- f_number: 1.89 to 3.48
- half_field_deg: 34.4 to 1.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 13 elements
and 9 aspheric surfaces. The focal length is 2.341 to 63.214 mm at f/1.89 to 3.48, with a half field
of 34.4 to 1.34 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 2.341 | 1.89 | 34.4 | 0.798 | 21.679 | 6.918 | 2.233 |
| 2 | 12.186 | 2.49 | 6.97 | 14.772 | 7.705 | 3.945 | 5.207 |
| 3 | 63.214 | 3.48 | 1.34 | 21.577 | 0.9 | 6.864 | 2.288 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -73.721 | 1.5 | 1.847 / 23.78 | element 1 |
| 2 | 54.25 | 4.2 | 1.593 / 68.62 | element 2 |
| 3 | -46.112 | 0.15 | air |  |
| 4 | 60.955 | 2.026 | 1.697 / 55.46 | element 3 |
| 5 | -165.279 | 0.15 | air |  |
| 6 | 22.622 | 1.889 | 1.883 / 40.81 | element 4 |
| 7 | 47.743 | d7 | air |  |
| 8 | 240.423 | 0.6 | 1.851 / 40.1 | element 5, asphere |
| 9 | 5.713 | 1.751 | air | asphere |
| 10 | -6.612 | 0.4 | 1.883 / 40.81 | element 6 |
| 11 | 9.38 | 1.4 | 1.946 / 17.98 | element 7 |
| 12 | -23.5 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 19.409 | 2.3 | 1.583 / 59.46 | element 8, asphere |
| 15 | -28.154 | d15 | air | asphere |
| 16 | 11.806 | 1.9 | 1.821 / 42.71 | element 9, asphere |
| 17 | infinity | 1 | 1.923 / 20.88 | element 10 |
| 18 | 9.845 | 1.812 | 1.639 / 55.45 | element 11 |
| 19 | -12.477 | d19 | air |  |
| 20 | 172.006 | 0.6 | 1.623 / 58.2 | element 12, asphere |
| 21 | 5.454 | 2.87 | air | asphere |
| 22 | 6.543 | 2.7 | 1.497 / 81.56 | element 13, asphere |
| 23 | -12.975 | 1.498 | air | asphere |
| 24 | infinity | 0.3 | 1.517 / 64.2 |  |
| 25 | infinity | 0.25 | air |  |
| 26 | infinity | 0.5 | 1.517 / 64.2 |  |
| 27 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -2.12E-04 | 1.3E-05 | 1.49E-06 | -5.03E-08 |
| 9 | 0 | -5.14E-04 | 1.88E-05 | -1.64E-06 | 6.86E-07 |
| 14 | 0 | -2.73E-04 | -1.68E-06 | 4.7E-07 | 0 |
| 15 | 0 | -2.46E-04 | 2.12E-06 | 4.23E-07 | 0 |
| 16 | 0 | -2.74E-04 | 1.07E-06 | 2.22E-08 | 0 |
| 20 | 0 | -1.57E-03 | 3.77E-04 | -4.15E-05 | 1.43E-06 |
| 21 | 0 | -1.91E-03 | 3.04E-04 | -2E-05 | -6.65E-07 |
| 22 | 0 | 8.88E-04 | -2.45E-04 | 5.16E-05 | -3.41E-06 |
| 23 | 0 | 3.62E-03 | -4.79E-04 | 1.05E-04 | -8E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.341 | mm | 0.00936 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.186 | mm | 0.0487 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 63.214 | mm | 0.253 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
