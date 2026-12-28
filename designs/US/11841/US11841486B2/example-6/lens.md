# Camera lens, 13 elements, 48.498 mm, f/1.03

- lens: US11841486B2/example-6
- source: US11841486B2
- example: Example 6, TABLE-US-00021 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.498
- f_number: 1.03
- half_field_deg: 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 48.498 mm at f/1.03, with a half field of
16.3 degrees.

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
- Half field: 16.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -247.95976 | 2.8 | 1.77791 / 26.1 | element 1 |
| 2 | 75.89689 | 11.01 | air |  |
| 3 | 114.39503 | 7 | 1.92286 / 18.9 | element 2 |
| 4 | -837.42367 | 0.1 | air |  |
| 5 | 69.26549 | 11 | 1.58525 / 61.72 | element 3 |
| 6 | 196.03197 | 0.1 | air |  |
| 7 | 84.81564 | 7.038 | 1.53775 / 74.7 | element 4 |
| 8 | 1034.21503 | 0.1 | air |  |
| 9 | 91.91092 | 5 | 1.53775 / 74.7 | element 5 |
| 10 | 177.41757 | 0.1 | air |  |
| 11 | 33.30279 | 12 | 1.883 / 39.22 | element 6 |
| 12 | -424.49645 | 1.51 | 1.72186 / 28.91 | element 7 |
| 13 | 61.07419 | 1.5 | air |  |
| 14 | 98.63832 | 1.5 | 1.91717 / 19.14 | element 8 |
| 15 | 21.0813 | 7 | air |  |
| 16 | infinity | 10.1 | air | stop |
| 17 | -22.42941 | 1.1 | 1.5878 / 39.22 | element 9 |
| 18 | 23.14403 | 7.4 | 1.883 / 39.22 | element 10 |
| 19 | -31.61388 | 1 | air |  |
| 20 | -33.94641 | 1.8 | 1.61724 / 36.28 | element 11, asphere |
| 21 | 173.48601 | 0.1 | air | asphere |
| 22 | 47.71113 | 7.271 | 1.81834 / 46.17 | element 12 |
| 23 | -26.72012 | 1.21 | 1.69584 / 30.3 | element 13 |
| 24 | -56.34422 | 14.4 | air |  |
| 25 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 20 | 0 | -2.3773046E-05 | 5.6674484E-06 | 5.6970844E-08 | -1.9176909E-07 | 1.9626233E-08 | 2.9049337E-09 | -6.6057808E-10 |
| 21 | 0 | 3.0929722E-06 | 4.8487684E-06 | -5.045691E-07 | 1.525801E-08 | 6.7914018E-09 | -1.552488E-09 | -1.1339723E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 20 | -1.9889473E-11 | 1.0577029E-11 | 7.5098137E-15 | -9.7929627E-14 | 7.5328476E-16 | 5.339813E-16 | -4.299277E-18 |
| 21 | 2.411589E-11 | -4.6114184E-13 | -1.866018E-13 | 3.8327989E-15 | 7.9224149E-16 | -7.760186E-18 | -1.7504256E-18 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 20 | -1.5949215E-18 | 7.7287369E-21 | 2.0144963E-21 |
| 21 | -2.1972718E-20 | 1.5807498E-21 | 7.7734912E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.498 | mm | 0.194 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
