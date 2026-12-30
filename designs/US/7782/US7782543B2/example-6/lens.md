# Zoom lens, 11 elements, 4.37 to 5.95 mm, f/3.4 to 3.6

- lens: US7782543B2/example-6
- source: US7782543B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.37 to 5.95
- f_number: 3.4 to 3.6
- half_field_deg: 41.58 to 33.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.37 to 5.95 mm at f/3.4
to 3.6, with a half field of 41.58 to 33.06 degrees. The table gives 5 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.37 | 3.4 | 41.58 | 0.8 | 17.08 | 5.66 | 1.1 | 2.72053 |
| 2 | 7.69 | 3.91 | 26.73 | 5.19 | 7.98 | 8.26 | 2.29 | 2.72099 |
| 3 | 35.1 | 5.69 | 6.3 | 25.68 | 0.97 | 18.35 | 0.64 | 2.72046 |
| 4 | 18.5 | 5.14 | 11.83 | 17.73 | 3.86 | 15.41 | 0.85 | 2.73365 |
| 5 | 5.95 | 3.6 | 33.06 | 2.39 | 10.58 | 6.37 | 2.23 | 2.71232 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.154 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | 23.910 | 4.6 | 1.48749 / 70.2 | element 2 |
| 3 | 104.921 | 0.2 | air |  |
| 4 | 28.022 | 3 | 1.69680 / 55.5 | element 3 |
| 5 | 66.714 | d5 | air |  |
| 6 | 141.854 | 1.1 | 1.85960 / 40.4 | element 4, asphere |
| 7 | 5.066 | 4.36 | air | asphere |
| 8 | -11.688 | 0.8 | 1.69680 / 55.5 | element 5 |
| 9 | -36.194 | 0.2 | air |  |
| 10 | 28.062 | 1.8 | 1.92286 / 18.9 | element 6 |
| 11 | -55.338 | d11 | air |  |
| 12 | infinity | -0.2 | air | stop |
| 13 | 8.903 | 2.5 | 1.68540 / 52.3 | element 7, asphere |
| 14 | -41.123 | 3.02 | air |  |
| 15 | 23.473 | 0.76 | 1.92286 / 18.9 | element 8 |
| 16 | 6.940 | 0.5 | air |  |
| 17 | 12.648 | 1.7 | 1.69680 / 55.5 | element 9 |
| 18 | -32.555 | d18 | air |  |
| 19 | 16.307 | 2.2 | 1.68540 / 52.3 | element 10, asphere |
| 20 | -44.972 | d20 | air |  |
| 21 | -91.464 | 0.6 | 1.69680 / 55.5 | element 11 |
| 22 | 92.915 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1465.74 | 8.10927E-05 | -1.0307E-06 | 4.68E-09 | 0 |
| 7 | -0.721778 | 9.68862E-05 | 9.30949E-06 | -7.11366E-08 | 0 |
| 13 | 2.92555 | -7.37954E-04 | -2.56766E-05 | 2.18221E-06 | -2.66664E-07 |
| 19 | 5.79008 | -2.56772E-04 | 4.16766E-06 | -1.99073E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.37 | mm | 0.0175 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 7.69 | mm | 0.0308 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.73 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 35.1 | mm | 0.14 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.3 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_4 | focal length | position 4 | 18.5 | mm | 0.074 | printed | TABLE-US-00006 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 11.83 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_5 | focal length | position 5 | 5.95 | mm | 0.0238 | printed | TABLE-US-00006 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 33.06 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, none, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22.
