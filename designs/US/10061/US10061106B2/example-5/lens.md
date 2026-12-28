# Zoom lens, 17 elements, 12.24 to 78.38 mm, f/4.08

- lens: US10061106B2/example-5
- source: US10061106B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 78.38
- f_number: 4.08
- half_field_deg: 41.98 to 7.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.24 to 78.38 mm at f/4.08,
with a half field of 41.98 to 7.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 12.24 | 4.08 | 41.975 | 0.6 | 38.68 | 2.5 | 4.4 |
| 2 | 30.98 | 4.08 | 19.115 | 19.78 | 13.03 | 10.48 | 11.88 |
| 3 | 78.38 | 4.08 | 7.65 | 52.91 | 1.2 | 20.35 | 12.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.864 | 2.5 | 1.85478 / 24.8 | element 1 |
| 2 | 93.63 | 4.81 | 1.497 / 81.54 | element 2 |
| 3 | -3355.271 | 0.15 | air |  |
| 4 | 60.642 | 4.43 | 1.497 / 81.54 | element 3 |
| 5 | 174.982 | d5 | air |  |
| 6 | 547.663 | 1.5 | 1.88202 / 37.22 | element 4, asphere |
| 7 | 16.167 | 8.05 | air | asphere |
| 8 | -23.902 | 1 | 1.618 / 63.4 | element 5 |
| 9 | 36.492 | 4.66 | 2.00069 / 25.46 | element 6 |
| 10 | -42.975 | 2.79 | air |  |
| 11 | -19.012 | 1 | 1.883 / 40.76 | element 7 |
| 12 | -30.591 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 26.075 | 4.08 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -282.871 | 4 | air | asphere |
| 16 | 35.853 | 3.75 | 1.497 / 81.54 | element 9 |
| 17 | -64.689 | 0.5 | air |  |
| 18 | 47.932 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 16.686 | 2.29 | 1.497 / 81.54 | element 11 |
| 20 | 24.749 | 1.2 | air |  |
| 21 | 23.568 | 0.9 | 1.85478 / 24.8 | element 12 |
| 22 | 16.012 | 5.57 | 1.58313 / 59.38 | element 13 |
| 23 | -50.961 | d23 | air | asphere |
| 24 | 214.189 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 12.571 | 2.64 | 1.8081 / 22.76 | element 15 |
| 26 | 18.917 | d26 | air |  |
| 27 | 44.742 | 7.78 | 1.497 / 81.54 | element 16, asphere |
| 28 | -24.96 | 1.3 | 1.90366 / 31.32 | element 17 |
| 29 | -29.434 | 14.36 | air |  |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.16835E-06 | 1.31298E-07 | -5.06743E-10 | 7.69634E-13 |
| 7 | 0 | -2.1926E-05 | 6.66708E-08 | 7.53277E-10 | -4.44491E-12 |
| 14 | 0 | -7.6524E-06 | -1.02176E-08 | 5.46368E-11 | 0 |
| 15 | 0 | 1.33574E-05 | -1.83553E-08 | 7.53148E-11 | 0 |
| 23 | 0 | 8.79672E-06 | 5.90701E-10 | 0 | 0 |
| 27 | 0 | -2.95297E-07 | 1.4618E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 30.98 | mm | 0.124 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 78.38 | mm | 0.314 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
