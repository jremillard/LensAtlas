# Zoom lens, 17 elements, 9.01 to 24 mm, f/4.12

- lens: US11372219B2/example-5
- source: US11372219B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.01 to 24
- f_number: 4.12
- half_field_deg: 67.4 to 42.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 17 elements and 4 aspheric surfaces. The focal length is 9.01 to 24 mm at f/4.12,
with a half field of 67.4 to 42.04 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d13 | d19 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.01 | 4.12 | 67.4 | 31.1 | 0.94 | 2.75 | 2.22 | 7.33 |
| 2 | 18.07 | 4.12 | 50.13 | 6.48 | 1.07 | 2.62 | 3.31 | 23.06 |
| 3 | 24 | 4.12 | 42.04 | 0.73 | 0.93 | 2.75 | 3.67 | 33.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.321 | 2.9 | 1.61544 / 44.6 | element 1 |
| 2 | 20.976 | 12.69 | air | asphere |
| 3 | 82.349 | 2.3 | 1.53775 / 74.7 | element 2, asphere |
| 4 | 29.492 | 6.15 | air |  |
| 5 | 31.456 | 2.1 | 2.00069 / 25.5 | element 3, asphere |
| 6 | 22.861 | 5.2 | air |  |
| 7 | 44.414 | 1.3 | 2.0509 / 26.9 | element 4 |
| 8 | 21.405 | 9.21 | air |  |
| 9 | -45.664 | 1.15 | 1.59522 / 67.7 | element 5 |
| 10 | 56.056 | 0.15 | air |  |
| 11 | 39.931 | 6.34 | 1.85478 / 24.8 | element 6 |
| 12 | -77.347 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 31.834 | 0.65 | 1.95906 / 17.5 | element 7 |
| 15 | 14 | 6.09 | 1.85025 / 30.1 | element 8 |
| 16 | -240.881 | 0.87 | air |  |
| 17 | -41.593 | 0.65 | 1.883 / 40.8 | element 9 |
| 18 | 20.971 | 4.77 | 1.92286 / 20.9 | element 10 |
| 19 | -109.959 | d19 | air |  |
| 20 | 16.014 | 0.95 | 2.0509 / 26.9 | element 11 |
| 21 | 12.492 | 7.56 | 1.497 / 81.5 | element 12 |
| 22 | -77.792 | 0.15 | air |  |
| 23 | 19.037 | 0.95 | 2.0509 / 26.9 | element 13 |
| 24 | 10.689 | 6.81 | 1.497 / 81.5 | element 14 |
| 25 | 210.395 | d25 | air |  |
| 26 | -67.49 | 1.18 | 1.90043 / 37.4 | element 15 |
| 27 | 23.987 | 4.37 | 1.497 / 81.5 | element 16 |
| 28 | -72.489 | d28 | air | asphere |
| 29 | -96.572 | 5.85 | 1.804 / 46.6 | element 17 |
| 30 | -37.459 | 11.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.737337 | -2.31563E-06 | -5.2613E-09 | 1.69229E-11 | -4.97111E-14 | 4.36407E-17 | -1.23662E-20 |
| 3 | 0 | -1.18734E-06 | 1.78311E-08 | -4.10347E-11 | 5.59043E-14 | -4.2972E-17 | 1.38568E-20 |
| 5 | 0 | -9.31815E-06 | -1.4459E-09 | -7.95301E-11 | 2.2829E-13 | -2.26814E-16 | 5.83121E-20 |
| 28 | 0 | 5.12114E-05 | 2.76391E-08 | 2.27567E-09 | -5.39353E-11 | 4.1542E-13 | -1.25628E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.01 | mm | 0.036 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.45 | mm | 0.0458 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 67.4 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 18.07 | mm | 0.0723 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 11.45 | mm | 0.0458 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 50.13 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 11.45 | mm | 0.0458 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 42.04 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_2` (calculated 22.336): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 11.5014): printed BF 11.45 at all positions, paraxial focus
  from the rounded telephoto spaces is 11.50.
