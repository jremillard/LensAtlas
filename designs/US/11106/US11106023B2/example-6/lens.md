# Zoom lens, 14 elements, 24.72 to 67.9 mm, f/4

- lens: US11106023B2/example-6
- source: US11106023B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.9
- f_number: 4
- half_field_deg: 44.7 to 16.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 14 elements and 4
aspheric surfaces. The focal length is 24.72 to 67.9 mm at f/4, with a half field of 44.7 to 16.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4 | 44.7 | 2 | 21.834 | 4.82 | 6.816 | 13.027 |
| 2 | 46.31 | 4.09 | 24 | 17.776 | 7.167 | 7.522 | 4.114 | 23.878 |
| 3 | 67.9 | 4 | 16.7 | 29.427 | 2.262 | 10.636 | 1 | 31.619 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.32635 | 2.039 | 1.80809 / 22.7 | element 1 |
| 2 | 41.9792 | 8.268 | 1.755 / 52.3 | element 2 |
| 3 | 207.34902 | d3 | air |  |
| 4 | 1000 | 2 | 1.82886 / 42.3 | element 3 |
| 5 | 15.73567 | 8.461 | air | asphere |
| 6 | -59.96573 | 1.5 | 1.49782 / 82.6 | element 4 |
| 7 | 49.78382 | 0.15 | air |  |
| 8 | 35.18437 | 4.075 | 1.98917 / 26.2 | element 5 |
| 9 | 1619.5804 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 25.5 | 4.17 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -65.45591 | 3.367 | air |  |
| 13 | -32.91804 | 3.671 | 1.83645 / 42.6 | element 7 |
| 14 | -14.77178 | 1.5 | 1.94754 / 27.1 | element 8 |
| 15 | -26.35178 | 0.15 | air |  |
| 16 | 26.26299 | 1.5 | 1.99662 / 26.6 | element 9 |
| 17 | 13.56251 | 3.695 | 1.64836 / 33.2 | element 10 |
| 18 | 37.92217 | d18 | air |  |
| 19 | -45.13942 | 1.5 | 1.58313 / 59.4 | element 11, asphere |
| 20 | -55.10622 | 4.314 | air |  |
| 21 | -45.22291 | 5 | 1.55332 / 71.7 | element 12 |
| 22 | -17.65257 | d22 | air | asphere |
| 23 | -60.30075 | 8.069 | 1.65648 / 32.5 | element 13 |
| 24 | -15.5 | 1.5 | 1.75698 / 36.7 | element 14 |
| 25 | 290.03399 | d25 | air |  |
| 26 | infinity | 1.5 | 1.5168 / 64.1 |  |
| 27 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 2.28397E-05 | 5.52091E-08 | -3.85159E-11 | 3.96575E-13 |
| 11 | 0 | -1.0242E-05 | -5.12185E-09 | -2.80701E-11 | -2.18997E-13 |
| 19 | 0 | -3.49441E-05 | -2.07361E-07 | 1.87328E-09 | -1.7079E-11 |
| 22 | 0 | 7.106E-06 | -6.76172E-08 | 4.93526E-10 | -2.53168E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 14.627 | mm | 0.0585 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.7 deg, position 1 | 21.7 | mm | 0.434 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 46.31 | mm | 0.185 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 25.478 | mm | 0.102 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 33.218 | mm | 0.133 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
