# Zoom lens, 19 elements, 16.4 to 34 mm, f/2.89

- lens: US10606047B2/example-9
- source: US10606047B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.89
- half_field_deg: 53.7 to 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 19 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.89, with a half field of 53.7 to
30.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d26 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.89 | 53.7 | 26.346 | 3 | 9.915 | 39.318 |
| 2 | 24.5 | 2.9 | 39.7 | 10.812 | 10.824 | 5.142 | 49.232 |
| 3 | 34 | 2.89 | 30.5 | 2 | 14.289 | 1.2 | 65.386 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.11174 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 18.42119 | 13.635 | air | asphere |
| 3 | -200 | 1.8 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 150.83577 | 3.187 | air |  |
| 5 | -71.42255 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 48.3279 | 1.2 | air |  |
| 7 | 47.89535 | 5.085 | 1.7552 / 27.6 | element 4 |
| 8 | -307.69627 | d8 | air |  |
| 9 | 78.39566 | 3.691 | 1.64769 / 33.7 | element 5 |
| 10 | -136.82539 | 0.1 | air |  |
| 11 | 51.47266 | 1 | 1.84666 / 23.8 | element 6 |
| 12 | 22.82138 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 80.58386 | 5.609 | air |  |
| 14 | 49.88728 | 6.745 | 1.497 / 81.7 | element 8 |
| 15 | -33.90595 | 1.4 | 1.84666 / 23.8 | element 9 |
| 16 | -49.81662 | d16 | air |  |
| 17 | infinity | 3.263 | air | stop |
| 18 | -39.95312 | 1.3 | 1.90366 / 31.3 | element 10 |
| 19 | 64.01831 | 0.1 | air |  |
| 20 | 63.23831 | 4.284 | 1.84666 / 23.8 | element 11 |
| 21 | -44.37778 | 2 | air |  |
| 22 | -46.75918 | 1.3 | 1.804 / 46.6 | element 12 |
| 23 | 31.68983 | 3.419 | 1.80518 / 25.4 | element 13 |
| 24 | 114.35109 | 1.5 | air | asphere |
| 25 | 63.5648 | 1.5 | 1.5168 / 63.9 | element 14 |
| 26 | 86.50782 | d26 | air |  |
| 27 | 36.38921 | 7.703 | 1.497 / 81.7 | element 15 |
| 28 | -41.41376 | 0.1 | air |  |
| 29 | 124.18153 | 7.172 | 1.497 / 81.7 | element 16 |
| 30 | -28 | 1.5 | 1.7495 / 35.2 | element 17 |
| 31 | 342.75794 | 0.5 | air |  |
| 32 | 55.54397 | 6.114 | 1.497 / 81.7 | element 18 |
| 33 | -70.97654 | 2 | 1.8061 / 41 | element 19 |
| 34 | -134.68679 | d34 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.01132E-06 | 2.29749E-10 | -3.77587E-12 | 4.80583E-15 |
| 2 | -1 | 6.00527E-06 | 7.03155E-09 | 1.86429E-11 | -6.86773E-14 |
| 3 | 0 | -4.66953E-06 | 2.82914E-09 | -1.27985E-11 | -4.47305E-14 |
| 24 | 0 | -2.84048E-06 | -2.44667E-11 | 8.10427E-12 | 8.75587E-16 |
| 34 | 0 | 9.32637E-06 | 4.56571E-09 | 4.948E-12 | 6.31371E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.318 | mm | 0.157 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.7 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 24.5 | mm | 0.098 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.232 | mm | 0.197 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.386 | mm | 0.262 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
