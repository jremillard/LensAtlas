# Zoom lens, 10 elements, 14.41 to 29.1 mm, f/4.1 to 6.33

- lens: US12625353B2/example-4
- source: US12625353B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.41 to 29.1
- f_number: 4.1 to 6.33
- half_field_deg: 43.63 to 25.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and apparatus including the same".
It has 10 elements and 4 aspheric surfaces. The focal length is 14.41 to 29.1 mm at f/4.1 to 6.33,
with a half field of 43.63 to 25.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 14.41 | 4.1 | 43.63 | 18.51 | 1.85 | 25 |
| 2 | 20.14 | 5.05 | 34.28 | 9.99 | 1 | 34.37 |
| 3 | 29.1 | 6.33 | 25.3 | 1.47 | 5.8 | 38.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.262 | 1 | 1.72916 / 54.7 | element 1 |
| 2 | 9.985 | 5.4 | air |  |
| 3 | -35.385 | 2.5 | 1.5311 / 55.9 | element 2, asphere |
| 4 | -755.464 | 2.44 | air | asphere |
| 5 | 46.902 | 1.64 | 1.85478 / 24.8 | element 3 |
| 6 | 488.012 | d6 | air |  |
| 7 | -168.032 | 2.24 | 1.48749 / 70.2 | element 4 |
| 8 | -40.753 | 2 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 19.791 | 3.74 | 1.6393 / 44.9 | element 5 |
| 11 | -17.793 | 1 | 1.95375 / 32.3 | element 6 |
| 12 | -76.638 | 7.22 | air |  |
| 13 | 24.497 | 1 | 1.8515 / 40.8 | element 7 |
| 14 | 10.262 | 4.36 | 1.497 / 81.5 | element 8 |
| 15 | -25.52 | d15 | air |  |
| 16 | 36.329 | 0.8 | 1.6968 / 55.5 | element 9 |
| 17 | 14.592 | 2.26 | air |  |
| 18 | 36.106 | 2.6 | 1.5311 / 55.9 | element 10, asphere |
| 19 | 1223.907 | d19 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.18307E-04 | -1.14848E-06 | -2.66019E-10 |
| 4 | 0 | 5.70551E-05 | -1.50977E-06 | 0 |
| 18 | 0 | -1.8666E-04 | -6.94419E-07 | -3.40874E-08 |
| 19 | 0 | -2.06765E-04 | -6.51244E-07 | -2.70431E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.41 | mm | 0.0576 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 25 | mm | 0.1 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.63 deg, position 1 | 11.29 | mm | 0.226 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 20.14 | mm | 0.0806 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.37 | mm | 0.137 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 34.28 deg, position 2 | 12.33 | mm | 0.247 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.09 | mm | 0.152 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 25.3 deg, position 3 | 13.08 | mm | 0.262 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
