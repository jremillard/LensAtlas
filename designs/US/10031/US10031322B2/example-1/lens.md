# Zoom lens, 9 elements, 4.59 to 13.23 mm, f/2.83 to 4.64

- lens: US10031322B2/example-1
- source: US10031322B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.59 to 13.23
- f_number: 2.83 to 4.64
- half_field_deg: 32.75 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Electronic image pickup system". It has 9
elements and 4 aspheric surfaces. The focal length is 4.59 to 13.23 mm at f/2.83 to 4.64, with a
half field of 32.75 to 11.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.59 | 2.8316 | 32.75 | 12.93741 | 2.61607 | 1.09671 | 1.00016 |
| 2 | 8.95 | 3.8724 | 17 | 5.34873 | 2.85689 | 5.22639 | 4.21405 |
| 3 | 13.23 | 4.6438 | 11.5 | 2 | 0.5 | 10.38165 | 4.71724 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.8147 | 3.8 | 1.734 / 51.47 | element 1 |
| 2 | infinity | 3.2 | 1.734 / 51.47 | element 2 |
| 3 | 6.2254 | 1.7202 | air |  |
| 4 | 424.9864 | 2.4297 | 1.84666 / 23.78 | element 3, asphere |
| 5 | -48.1247 | d5 | air |  |
| 6 | infinity | 0.5 | air | stop |
| 7 | 17.8731 | 2 | 1.58913 / 61.26 | element 4, asphere |
| 8 | -16.6911 | d8 | air |  |
| 9 | 7.9903 | 6.2379 | 1.48749 / 70.23 | element 5 |
| 10 | -14.7007 | 0.8488 | 1.84666 / 23.78 | element 6 |
| 11 | 7.0178 | 1.1903 | air |  |
| 12 | 11.2307 | 1.6307 | 1.84666 / 23.78 | element 7 |
| 13 | -24.54 | d13 | air |  |
| 14 | 18.1763 | 0.5 | 1.84666 / 23.78 | element 8 |
| 15 | 5.911 | d15 | air | asphere |
| 16 | 14.1876 | 3 | 1.58913 / 61.26 | element 9 |
| 17 | -7.1178 | 0.5006 | air | asphere |
| 18 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 19 | infinity | 1.8 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.1914 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.0195 | 5.4111E-04 | 2.1984E-08 | 4.5957E-07 | -1.0754E-08 |
| 7 | 5.8821 | -2.7575E-04 | 5.8194E-06 | -7.9649E-07 | 3.4848E-08 |
| 15 | -3.6043 | 2.615E-03 | -8.5623E-06 | -2.8972E-06 | 1.5174E-07 |
| 17 | 0.8882 | 1.114E-03 | -8.5962E-06 | 3.9677E-07 | 3.1086E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.59 | mm | 0.0184 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.95 | mm | 0.0358 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 13.23 | mm | 0.0529 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
