# Zoom lens, 8 elements, 4.39 to 41.7 mm, f/2.97 to 6.08

- lens: US8625204B2/example-3
- source: US8625204B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.39 to 41.7
- f_number: 2.97 to 6.08
- half_field_deg: 37.19 to 5.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the zoom lens". It has 8 elements and 6 aspheric surfaces. The focal length is 4.39 to
41.7 mm at f/2.97 to 6.08, with a half field of 37.19 to 5.31 degrees. The table gives 3 positions.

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
| 1 | 4.39 | 2.97 | 37.19 | 0.7 | 15.24 | 3.65 | 3.16 |
| 2 | 10.03 | 4 | 21.12 | 4.69 | 5.46 | 5.48 | 6.5 |
| 3 | 41.7 | 6.08 | 5.31 | 23.68 | 0.68 | 18.94 | 5.72 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.181 | 0.7 | 2.14352 / 17.8 | element 1 |
| 2 | 20.208 | 3 | 1.6516 / 58.5 | element 2 |
| 3 | 124.032 | d3 | air |  |
| 4 | 101.445 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 6.376 | 3.21 | air | asphere |
| 6 | -20.647 | 0.55 | 1.61766 / 57.9 | element 4 |
| 7 | 17.962 | 0.15 | air |  |
| 8 | 12.49 | 1.17 | 1.94595 / 18 | element 5 |
| 9 | 44.187 | d9 | air |  |
| 10 | infinity | 0 | air | stop |
| 11 | 4.42 | 1.58 | 1.60801 / 63.6 | element 6, asphere |
| 12 | -43.444 | 0.25 | air | asphere |
| 13 | 4.964 | 0.55 | 1.94595 / 18 | element 7 |
| 14 | 3.34 | 0.73 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 10.357 | 1.28 | 1.55332 / 71.7 | element 8, asphere |
| 17 | 35.807 | d17 | air | asphere |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 2.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 165.312 | 1.43783E-04 | 3.47224E-06 | -2.0788E-07 | 1.97588E-09 |
| 5 | -0.287386 | 3.90291E-04 | 1.67461E-05 | 5.8163E-07 | -2.54468E-08 |
| 11 | -0.105698 | -7.23727E-04 | 6.17574E-05 | -1.38176E-05 | 1.89643E-06 |
| 12 | -46.8533 | 4.0389E-04 | 1.12883E-04 | -1.86634E-05 | 2.74382E-06 |
| 16 | -2.22524 | 3.24893E-04 | -4.15533E-06 | -2.09679E-06 | 1.59232E-07 |
| 17 | -3.78909 | 1.8504E-04 | 1.07268E-05 | -4.24845E-06 | 2.54174E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.0176 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.42 | mm | 0.00968 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.19 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.03 | mm | 0.0401 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.42 | mm | 0.00968 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.12 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 41.7 | mm | 0.167 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.42 | mm | 0.0209 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.31 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.84315), `ih_2` (calculated 3.71705), `ih_3` (calculated
  4.00511): the printed height is that without distortion.
