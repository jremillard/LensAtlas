# Zoom lens, 11 elements, 4.55 to 87.83 mm, f/3.07 to 6.72

- lens: US9088724B2/example-8
- source: US9088724B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 87.83
- f_number: 3.07 to 6.72
- half_field_deg: 40.91 to 2.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 7 aspheric surfaces. The focal length is 4.55 to 87.83 mm at f/3.07 to
6.72, with a half field of 40.91 to 2.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.07 | 40.91 | 0.34 | 21.76 | 2.09 | 1.5 | 4.11 |
| 2 | 19.86 | 5.13 | 10.54 | 12.88 | 6.96 | 4.47 | 8.64 | 2.6 |
| 3 | 87.83 | 6.72 | 2.47 | 27.24 | 0.1 | 4.86 | 13.84 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.128 | 1 | 1.90366 / 31.32 | element 1 |
| 2 | 18.091 | 0.1 | air |  |
| 3 | 16.314 | 3.9 | 1.497 / 81.54 | element 2, asphere |
| 4 | -103.977 | d4 | air | asphere |
| 5 | -148.933 | 0.5 | 2.001 / 29.13 | element 3 |
| 6 | 6.961 | 2.46 | air |  |
| 7 | -10.446 | 0.5 | 1.72903 / 54.04 | element 4, asphere |
| 8 | 127.312 | 0.14 | air | asphere |
| 9 | 27.188 | 1.99 | 1.94595 / 17.98 | element 5 |
| 10 | -24.426 | d10 | air |  |
| 11 | infinity | 0.66 | air | stop |
| 12 | 6.246 | 2.2 | 1.58313 / 59.38 | element 6, asphere |
| 13 | -25.432 | 0.32 | air | asphere |
| 14 | 12.829 | 1.64 | 1.58913 / 61.14 | element 7 |
| 15 | -68.791 | 0.5 | 1.91082 / 35.25 | element 8 |
| 16 | 4.508 | 0.13 | air |  |
| 17 | 4.806 | 2.29 | 1.51633 / 64.14 | element 9 |
| 18 | -11.91 | d18 | air |  |
| 19 | -43.457 | 0.52 | 1.5311 / 55.91 | element 10 |
| 20 | 5.682 | d20 | air |  |
| 21 | 106.839 | 2.35 | 1.5311 / 55.91 | element 11 |
| 22 | -9.301 | d22 | air | asphere |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -9.99155E-06 | 2.07988E-09 | 0 |
| 4 | 0 | -5.70393E-07 | 3.98849E-08 | 0 |
| 7 | 0 | -4.46296E-05 | 1.37943E-06 | 0 |
| 8 | 0 | -1.23087E-04 | 1.7402E-06 | 0 |
| 12 | 0 | -2.91745E-04 | -4.15026E-07 | 3.9439E-09 |
| 13 | 0 | 4.23024E-04 | 6.65256E-07 | 3.11395E-08 |
| 22 | 0 | 3.90756E-04 | -4.28271E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.91 deg, position 1 | 3.39 | mm | 0.0678 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 19.86 | mm | 0.0794 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 87.83 | mm | 0.351 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
