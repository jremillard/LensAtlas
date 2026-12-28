# Zoom lens, 9 elements, 14.49 to 40.531 mm, f/3.64 to 5.82

- lens: US8659836B2/embodiment-3
- source: US8659836B2
- example: Embodiment 3, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.531
- f_number: 3.64 to 5.82
- half_field_deg: 40.74 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 9 aspheric surfaces. The focal length is 14.49
to 40.531 mm at f/3.64 to 5.82, with a half field of 40.74 to 14.8 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.49 | 3.64052 | 40.7393 | 17.0263 | 2.0982 | 6.5149 | 14.198329 |
| 2 | 24.2333 | 5.30524 | 24.2538 | 6.6402 | 6.5958 | 7.2075 | 14.198044 |
| 3 | 40.5305 | 5.82465 | 14.7974 | 0.6 | 13.449 | 9.288 | 14.197644 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.2923 | 0.8 | 1.854 / 40.4 | element 1 |
| 2 | 8.676 | 5.4016 | air | asphere |
| 3 | -16.2072 | 0.5 | 1.587 / 59.6 | element 2, asphere |
| 4 | -1000 | 0.2 | air | asphere |
| 5 | 22.1946 | 1.1955 | 1.94595 / 18 | element 3 |
| 6 | 41.05 | d6 | air |  |
| 7 | 11.8979 | 2.0164 | 1.772 / 50 | element 4, asphere |
| 8 | -1000 | 1 | air | asphere |
| 9 | infinity | 2.0005 | air | stop |
| 10 | 25.4149 | 0.6097 | 1.90366 / 31.3 | element 5 |
| 11 | 7.3431 | 2.7245 | 1.497 / 81.6 | element 6 |
| 12 | -32.7694 | 1.5 | air |  |
| 13 | 35.2057 | 1.2 | 1.58144 / 40.9 | element 7 |
| 14 | -84.8164 | d14 | air |  |
| 15 | 88.4075 | 0.4 | 1.772 / 50 | element 8, asphere |
| 16 | 10.6815 | d16 | air | asphere |
| 17 | 43.3666 | 3.1821 | 1.772 / 50 | element 9, asphere |
| 18 | -62.7682 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.06801E-05 | -4.39134E-07 | 0 | 0 |
| 3 | 0 | 8.56489E-05 | -3.01545E-06 | 8.96551E-08 | -9.28937E-10 |
| 4 | 0 | 6.83135E-05 | -2.9748E-06 | 8.0098E-08 | -8.80025E-10 |
| 7 | 0 | -4.46329E-05 | 1.75922E-08 | -1.42462E-09 | -1.21765E-09 |
| 8 | 0 | 4.28143E-05 | -7.46372E-08 | -9.68814E-09 | -1.12675E-09 |
| 15 | 0 | 1E-04 | -1.1484E-05 | 2.92734E-07 | -2.72603E-09 |
| 16 | 0 | 1.2126E-04 | -1.19724E-05 | 2.12051E-07 | -1.09962E-09 |
| 17 | 0 | 7.88014E-05 | -1.03845E-06 | 1.2438E-08 | -9.13702E-11 |
| 18 | 0 | 5.73332E-05 | -1.14586E-06 | 1.46635E-08 | -1.02358E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.49 | mm | 0.058 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.7393 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 24.2333 | mm | 0.0969 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 40.5305 | mm | 0.162 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
