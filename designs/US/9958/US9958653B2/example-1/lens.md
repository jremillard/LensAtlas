# Wide-angle lens, 14 elements, 12.37 mm, f/1.29

- lens: US9958653B2/example-1
- source: US9958653B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.37
- f_number: 1.29
- half_field_deg: 45.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical
apparatus including the same". It has 14 elements and 4 aspheric surfaces. The focal length is 12.37
mm at f/1.29, with a half field of 45.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 15.91 | 4.92 | air |  |
| 3 | 22.804 | 1.5 | 1.497 / 81.61 | element 2 |
| 4 | 13.911 | 5.69 | air |  |
| 5 | 46.637 | 1.5 | 1.7432 / 49.34 | element 3 |
| 6 | 18.515 | 3.21 | air | asphere |
| 7 | 129.872 | 2.66 | 2.001 / 29.13 | element 4 |
| 8 | -86.634 | 0.4 | air |  |
| 9 | 33.953 | 4.06 | 2.001 / 29.13 | element 5 |
| 10 | -103.511 | 1 | 1.54814 / 45.79 | element 6 |
| 11 | 18.116 | 7.11 | air |  |
| 12 | -43.091 | 1.2 | 1.84666 / 23.78 | element 7 |
| 13 | 18.546 | 6.63 | 1.72 / 43.69 | element 8 |
| 14 | -54.065 | 1.4 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 65.628 | 6.75 | 1.91082 / 35.25 | element 9 |
| 17 | -28.862 | 0.4 | air |  |
| 18 | 39.343 | 7.33 | 1.497 / 81.61 | element 10 |
| 19 | -20.569 | 1.2 | 2.001 / 29.13 | element 11 |
| 20 | -53.055 | 2.1 | air |  |
| 21 | 76.582 | 1.2 | 1.7432 / 49.34 | element 12, asphere |
| 22 | 22.423 | 6.05 | air | asphere |
| 23 | 44.175 | 6.76 | 1.61881 / 63.85 | element 13 |
| 24 | -17.602 | 0.4 | air | asphere |
| 25 | -52.627 | 1.5 | 1.80518 / 25.42 | element 14 |
| 26 | -117478.336 | 11.34 | air |  |
| 27 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.8437E-05 | -5.06577E-08 | -3.20158E-10 | -1.50045E-12 |
| 21 | 0 | 1.32953E-05 | -6.53919E-08 | 3.2008E-10 | 0 |
| 22 | 0 | 3.17365E-05 | -6.64637E-08 | 5.90911E-10 | 0 |
| 24 | 0 | 4.95207E-05 | -7.03512E-08 | 2.17058E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.37 | mm | 0.0495 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.9 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
