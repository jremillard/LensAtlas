# Telephoto lens, 13 elements, 130.95 mm, f/1.85

- lens: US11899278B2/example-1
- source: US11899278B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 130.95
- f_number: 1.85
- half_field_deg: 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Sony Group Corporation from the patent "Imaging lens and imaging apparatus". It
has 13 elements and one aspheric surface. The focal length is 130.95 mm at f/1.85, with a half field
of 9.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.6359 | 8.6799 | 1.61997 / 63.88 | element 1 |
| 2 | 181.1834 | 0.4 | air |  |
| 3 | 54.6341 | 11.4782 | 1.437 / 95.1 | element 2 |
| 4 | 233.0436 | 1.8824 | air |  |
| 5 | 208.5222 | 2.65 | 1.72047 / 34.71 | element 3 |
| 6 | 41.4576 | 0.3 | air |  |
| 7 | 42.3083 | 11.5 | 1.59282 / 68.63 | element 4 |
| 8 | 276.9603 | 0.4 | air |  |
| 9 | 71.084 | 5.5858 | 1.58313 / 59.38 | element 5, asphere |
| 10 | 181.156 | 3 | air |  |
| 11 | 122.3523 | 3.1014 | 1.95906 / 17.47 | element 6 |
| 12 | 473.0091 | 1.9 | 1.7725 / 49.62 | element 7 |
| 13 | 34.4892 | 5.9178 | air |  |
| 14 | 294.4306 | 1.6 | 1.72916 / 54.67 | element 8 |
| 15 | 94.0758 | 17.088 | air |  |
| 16 | infinity | 12.6914 | air | stop |
| 17 | 79.1944 | 1.25 | 1.74077 / 27.76 | element 9 |
| 18 | 42.8515 | 5.5 | 1.61997 / 63.88 | element 10 |
| 19 | -85.5729 | 11.964 | air |  |
| 20 | -692.7243 | 9.1465 | 1.8061 / 33.27 | element 11 |
| 21 | -38.95 | 1.29 | 1.51742 / 52.15 | element 12 |
| 22 | 278.8445 | 5 | air |  |
| 23 | -51.8751 | 1.28 | 1.8919 / 37.13 | element 13 |
| 24 | -292.7369 | 17.8946 | air |  |
| 25 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.343732E-06 | -3.875437E-10 | -7.218747E-14 | 1.266821E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 130.95 | mm | 0.524 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.38 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
