# Zoom lens, 9 elements, 4.653 to 34.893 mm, f/3.39 to 6.13

- lens: US8014079B2/table-8
- source: US8014079B2
- example: Table 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.653 to 34.893
- f_number: 3.39 to 6.13
- half_field_deg: 41.34 to 6.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 6 aspheric surfaces. The focal length is 4.653 to 34.893 mm at f/3.39 to 6.13,
with a half field of 41.34 to 6.29 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6532 | 3.39062 | 41.3389 | 0.33 | 11.025 | 3.2861 | 4.4198 | 0.847507 |
| 2 | 12.7463 | 4.90571 | 16.7103 | 6.2145 | 4.795 | 9.9694 | 4.5396 | 0.821105 |
| 3 | 34.8928 | 6.12988 | 6.2911 | 13 | 0.89 | 15.6596 | 3.4926 | 0.851895 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.5745 | 0.5 | 1.84666 / 23.8 | element 1 |
| 2 | 11.617 | 3.12 | 1.58332 / 59.1 | element 2 |
| 3 | -123.691 | d3 | air | asphere |
| 4 | -130.315 | 0.3 | 1.8047 / 41 | element 3 |
| 5 | 4.467 | 2.52 | air | asphere |
| 6 | -15.053 | 0.3 | 1.816 / 46.6 | element 4 |
| 7 | 80.658 | 0.17 | air |  |
| 8 | 13.14 | 0.98 | 1.94595 / 18 | element 5 |
| 9 | infinity | d9 | air |  |
| 10 | infinity | 0.3 | air | stop |
| 11 | 4.452 | 2.41 | 1.51845 / 70 | element 6, asphere |
| 12 | -12.787 | 0.15 | air | asphere |
| 13 | 5.787 | 0.94 | 1.65128 / 38.3 | element 7 |
| 14 | 14.226 | 0.4 | 1.84666 / 23.8 | element 8 |
| 15 | 3.655 | d15 | air |  |
| 16 | 15.8812 | 1.4808 | 1.58332 / 59.1 | element 9, asphere |
| 17 | -41.564 | d17 | air | asphere |
| 18 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.11781E-06 | 1.29957E-06 | -6.71076E-08 | 1.83321E-09 | -2.64889E-11 | 1.58897E-13 |
| 5 | 0 | -5.41893E-04 | -2.74186E-05 | 6.68199E-06 | -1.14304E-06 | 7.39873E-08 | -2.04786E-09 |
| 11 | 0 | -7.23575E-04 | 1.26368E-04 | -3.8613E-05 | 7.68227E-06 | 1.54012E-07 | -9.57976E-08 |
| 12 | 0 | 1.78219E-03 | 2.08679E-04 | -6.97604E-05 | 1.8795E-05 | -1.02863E-06 | -5.57732E-08 |
| 16 | 0 | 1.30949E-03 | -1.04056E-04 | 5.71297E-06 | -1.30572E-07 | 0 | 0 |
| 17 | 0 | 1.62164E-03 | -1.33226E-04 | 6.62129E-06 | -1.45371E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6532 | mm | 0.0186 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.8476 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.3389 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 12.7463 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.82135 | mm | 0.00637 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 34.8928 | mm | 0.14 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.85243 | mm | 0.0174 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
