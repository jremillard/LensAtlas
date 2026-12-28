# Zoom lens, 9 elements, 5.004 to 14.598 mm, f/2.84 to 3.64

- lens: US7085071B2/data-6
- source: US7085071B2
- example: Numerical Data 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.004 to 14.598
- f_number: 2.84 to 3.64
- half_field_deg: 32.8 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 9 elements and 6 aspheric
surfaces. The focal length is 5.004 to 14.598 mm at f/2.84 to 3.64, with a half field of 32.8 to
11.6 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d14 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.00359 | 2.8371 | 32.8 | 0.89636 | 6.96426 | 7.10397 | 1.19908 | 4.50865 |
| 2 | 8.70107 | 2.9921 | 19.6 | 4.65046 | 3.20337 | 5.09174 | 3.51609 | 4.20999 |
| 3 | 14.59781 | 3.6383 | 11.6 | 6.86473 | 0.99606 | 0.99909 | 10.31281 | 1.49972 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.4447 | 12.5 | 1.58423 / 30.49 | element 1, asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 8.0527 | 3 | 1.58313 / 59.38 | element 2, asphere |
| 4 | -126.7237 | d4 | air |  |
| 5 | -21.501 | 0.9 | 1.58313 / 59.38 | element 3, asphere |
| 6 | 4.2823 | 1.2981 | air | asphere |
| 7 | 6.2089 | 1.1 | 1.84666 / 23.78 | element 4 |
| 8 | 7.351 | d8 | air |  |
| 9 | infinity | 0.9 | air | stop |
| 10 | 12.4056 | 1 | 1.6968 / 55.53 | element 5 |
| 11 | 44.232 | d11 | air |  |
| 12 | 125.2942 | 2.2991 | 1.7432 / 49.34 | element 6, asphere |
| 13 | -6.2522 | 0.7 | 1.84666 / 23.78 | element 7 |
| 14 | -12.5341 | d14 | air |  |
| 15 | 7.1355 | 2.3 | 1.58313 / 59.38 | element 8, asphere |
| 16 | infinity | 0.7 | 1.84666 / 23.78 | element 9 |
| 17 | 17.7188 | d17 | air |  |
| 18 | infinity | 1.05 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.8 | air |  |
| 20 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.98E-04 | -1.8009E-06 | 6.3574E-09 |
| 3 | 0 | -3.1272E-04 | -1.8231E-06 | -3.2028E-08 |
| 5 | 0 | 1.1475E-03 | -2.2166E-05 | 2.6509E-07 |
| 6 | 0 | 6.0242E-04 | 1.2705E-05 | -6.3903E-07 |
| 12 | 0 | 1.3506E-04 | -1.0082E-05 | 2.6974E-07 |
| 15 | 0 | -3.7663E-04 | 8.2582E-06 | -2.8872E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.00359 | mm | 0.02 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.8 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 8.70107 | mm | 0.0348 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.6 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 14.59781 | mm | 0.0584 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.6 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
