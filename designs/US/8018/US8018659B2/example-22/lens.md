# Zoom lens, 13 elements, 6.052 to 29.958 mm, f/3.44 to 5.9

- lens: US8018659B2/example-22
- source: US8018659B2
- example: Numerical Example 22, TABLE-US-00086 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.052 to 29.958
- f_number: 3.44 to 5.9
- half_field_deg: 36.1 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 13 elements and 9 aspheric surfaces. The focal
length is 6.052 to 29.958 mm at f/3.44 to 5.9, with a half field of 36.1 to 7.2 degrees. The table
gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d15 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.05246 | 3.4418 | 36.1 | 0.59837 | 8.90529 | 6.97823 | 3.60819 | 5.5732 |
| 2 | 13.53342 | 4.0614 | 15.9 | 5.38111 | 4.13335 | 4.84538 | 5.34088 | 5.95709 |
| 3 | 29.95794 | 5.9 | 7.2 | 8.10776 | 1.39591 | 1.19776 | 13.46137 | 1.50052 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.7801 | 1 | 2.14352 / 17.77 | element 1 |
| 2 | 10.4674 | 2 | air |  |
| 3 | infinity | 9.8 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 57.5878 | 0.1 | 1.63494 / 23.22 | element 2, asphere |
| 6 | 24.4109 | 2.4 | 1.8061 / 40.92 | element 3, asphere |
| 7 | -25.9249 | 0.15 | air | asphere |
| 8 | 19.6941 | 1.8 | 1.8061 / 40.92 | element 4 |
| 9 | -104.0816 | d9 | air |  |
| 10 | -46.5255 | 0.5 | 1.816 / 46.62 | element 5 |
| 11 | 11.8487 | 0.9 | air |  |
| 12 | -15.9173 | 0.6 | 1.6935 / 53.21 | element 6, asphere |
| 13 | 10.1569 | 0.5 | 1.73 / 16.5 | element 7, asphere |
| 14 | 102.1849 | d14 | air | asphere |
| 15 | infinity | d15 | air | stop |
| 16 | 7.5583 | 2.5 | 1.83481 / 42.71 | element 8, asphere |
| 17 | -23.9703 | 0.15 | air | asphere |
| 18 | 15.0114 | 1.6 | 1.6968 / 55.53 | element 9 |
| 19 | -21.1796 | 0.5 | 2.00069 / 25.46 | element 10 |
| 20 | 6.7941 | d20 | air |  |
| 21 | 11.3456 | 1.6 | 1.5254 / 56.25 | element 11, asphere |
| 22 | -132.5592 | d22 | air |  |
| 23 | -8.3919 | 0.6 | 2.14352 / 17.77 | element 12 |
| 24 | -29.541 | 2 | 1.51633 / 64.14 | element 13 |
| 25 | -6.6963 | 0.6 | air |  |
| 26 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.8005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.3349 | 1.1045E-04 | -3.9973E-06 | 6.1093E-08 |
| 6 | -0.018 | -8.0112E-05 | 1.0261E-05 | -2.8958E-07 |
| 7 | -0.0596 | 4.4889E-05 | -8.9801E-07 | -1.4756E-08 |
| 12 | -0.3292 | 9.0701E-04 | -1.0864E-04 | 4.3549E-06 |
| 13 | -1 | 2E-04 | 0 | 0 |
| 14 | 2.5284 | 6.5779E-04 | -7.5772E-05 | 3.5817E-06 |
| 16 | -0.5897 | 1.8059E-04 | 1.635E-05 | 1.5709E-06 |
| 17 | -0.7459 | 6.0932E-04 | 1.3233E-05 | 3.0884E-06 |
| 21 | -0.697 | -1.8793E-04 | 2.4704E-05 | -8.8962E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05246 | mm | 0.0242 | printed | TABLE-US-00086 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.80053 | mm | 0.006 | printed | TABLE-US-00086 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.1 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00086 or the text next to it |
| f_2 | focal length | position 2 | 13.53342 | mm | 0.0541 | printed | TABLE-US-00086 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.80053 | mm | 0.00677 | printed | TABLE-US-00086 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.9 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00086 or the text next to it |
| f_3 | focal length | position 3 | 29.95794 | mm | 0.12 | printed | TABLE-US-00086 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.80053 | mm | 0.015 | printed | TABLE-US-00086 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.2 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00086 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_2` (calculated 0.811074): patent repeats one BF (the last thickness) for
  all positions; the middle-position spaces put the paraxial focus at 0.811.
