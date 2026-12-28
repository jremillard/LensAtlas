# Camera lens, 13 elements, 36.5 mm, f/1.86

- lens: US12386162B2/example-16
- source: US12386162B2
- example: Example 16, TABLE-US-00016 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.5
- f_number: 1.86
- half_field_deg: 30.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 13 elements and 4 aspheric surfaces. The focal length is 36.5
mm at f/1.86, with a half field of 30.8 degrees.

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
- Half field: 30.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -133.60683 | 2 | 1.71736 / 29.6 | element 1 |
| 2 | 32.5462 | 8.076 | air |  |
| 3 | 388.71645 | 2.5 | 1.48749 / 70.3 | element 2 |
| 4 | 65.47753 | 4 | 1.94595 / 18 | element 3 |
| 5 | 219.57835 | 0.1 | air |  |
| 6 | 57.60424 | 7 | 1.603 / 65.4 | element 4 |
| 7 | -387.08519 | 6.523 | air |  |
| 8 | 44.24367 | 6 | 1.7725 / 49.6 | element 5, asphere |
| 9 | -104.5283 | 0.2 | air |  |
| 10 | 31.0949 | 9 | 1.59319 / 67.9 | element 6 |
| 11 | -42.99037 | 1.5 | 1.6727 / 32.2 | element 7 |
| 12 | 20.68411 | 5.399 | air |  |
| 13 | infinity | 6.258 | air | stop |
| 14 | infinity | 3 | air |  |
| 15 | -23.39527 | 1 | 1.6727 / 32.2 | element 8 |
| 16 | -374.05277 | 0.224 | air |  |
| 17 | 89.21164 | 4 | 1.77377 / 47.2 | element 9, asphere |
| 18 | -62.00927 | 1.388 | air | asphere |
| 19 | -586.47623 | 4.5 | 1.59319 / 67.9 | element 10 |
| 20 | -38.88857 | 0.5 | air |  |
| 21 | -100 | 5.5 | 1.59319 / 67.9 | element 11 |
| 22 | -29.94109 | 0.509 | air |  |
| 23 | 59.66877 | 3 | 1.94595 / 18 | element 12 |
| 24 | 59.44379 | 6.722 | air |  |
| 25 | -32.82899 | 1.5 | 1.64769 / 33.7 | element 13, asphere |
| 26 | -177.92654 | 7 | air |  |
| 27 | infinity | 1.6 | 1.5168 / 63.9 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.04917E-06 | -1.42831E-09 | 4.66129E-12 | -6.33796E-15 |
| 17 | 0 | 1.6596E-05 | 5.96989E-08 | -6.57382E-11 | 1.19611E-13 |
| 18 | 0 | 2.95825E-05 | 7.91633E-08 | 0 | 0 |
| 25 | 0 | 4.39415E-06 | -1.10198E-08 | 5.26933E-11 | -1.66739E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.5 | mm | 0.146 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 9.6 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.8 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
