# Zoom lens, 8 elements, 4.4 to 34 mm, f/3.23 to 6.08

- lens: US8625204B2/example-2
- source: US8625204B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 34
- f_number: 3.23 to 6.08
- half_field_deg: 37.14 to 6.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the zoom lens". It has 8 elements and 6 aspheric surfaces. The focal length is 4.4 to 34
mm at f/3.23 to 6.08, with a half field of 37.14 to 6.5 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 3.23 | 37.14 | 0.92 | 14.46 | 3.83 | 3.11 |
| 2 | 11.53 | 4.26 | 18.57 | 8.28 | 5.72 | 5.92 | 6.03 |
| 3 | 34 | 6.08 | 6.5 | 16.44 | 0.95 | 14.98 | 8.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.64 | 0.5 | 2.14352 / 17.8 | element 1 |
| 2 | 20.076 | 3 | 1.72916 / 54.7 | element 2 |
| 3 | 526.919 | d3 | air |  |
| 4 | 117.52 | 0.5 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 5.536 | 2.79 | air | asphere |
| 6 | -17.976 | 0.3 | 1.61766 / 57.9 | element 4 |
| 7 | 21.173 | 0.15 | air |  |
| 8 | 11.793 | 1.1 | 1.94595 / 18 | element 5 |
| 9 | 41.899 | d9 | air |  |
| 10 | infinity | 0 | air | stop |
| 11 | 4.431 | 1.58 | 1.60801 / 63.6 | element 6, asphere |
| 12 | -38.15 | 0.25 | air | asphere |
| 13 | 4.986 | 0.55 | 1.94595 / 18 | element 7 |
| 14 | 3.361 | 0.73 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 9.497 | 1.28 | 1.55332 / 71.7 | element 8, asphere |
| 17 | 28.353 | d17 | air | asphere |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 2.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 361.947 | -1.95585E-04 | 6.69951E-06 | -1.40824E-07 | -5.75275E-10 |
| 5 | -0.589189 | 3.27647E-04 | -4.65785E-06 | 2.94644E-06 | -1.08576E-07 |
| 11 | -0.0759968 | -7.5317E-04 | 4.48745E-05 | -1.43274E-05 | 2.18422E-06 |
| 12 | -38.4147 | 4.17036E-04 | 1.13711E-04 | -2.43349E-05 | 3.66953E-06 |
| 16 | 0.977128 | 5.02537E-05 | 1.3867E-05 | 1.16733E-06 | 9.66865E-08 |
| 17 | 22.8117 | 1.56496E-04 | 4.88771E-05 | -2.47583E-06 | 3.13609E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.42 | mm | 0.00968 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.14 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11.53 | mm | 0.0461 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.42 | mm | 0.00968 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.57 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.42 | mm | 0.017 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.5 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.82144), `ih_3` (calculated 4.00955): the printed height
  is that without distortion.
