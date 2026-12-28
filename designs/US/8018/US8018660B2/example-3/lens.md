# Zoom lens, 11 elements, 4.37 to 47.83 mm, f/1.99 to 3

- lens: US8018660B2/example-3
- source: US8018660B2
- example: Numerical Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.37 to 47.83
- f_number: 1.99 to 3
- half_field_deg: 27.26 to 2.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 4.37 to 47.83
mm at f/1.99 to 3, with a half field of 27.26 to 2.69 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.37 | 1.99 | 27.26 | 0.7 | 18.5 | 5.37 | 5.95 |
| 2 | 20 | 2.76 | 6.42 | 13.53 | 5.66 | 2.3 | 9.03 |
| 3 | 47.83 | 3 | 2.69 | 17.59 | 1.61 | 6.8 | 4.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.786 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 20.232 | 3.96 | 1.60311 / 60.6 | element 2 |
| 3 | -2159.128 | 0.18 | air |  |
| 4 | 18.26 | 2.54 | 1.6968 / 55.5 | element 3 |
| 5 | 49.651 | d5 | air |  |
| 6 | 42.18 | 0.65 | 1.883 / 40.8 | element 4 |
| 7 | 5.328 | 2.31 | air |  |
| 8 | -19.325 | 0.6 | 1.713 / 53.9 | element 5 |
| 9 | 12.919 | 0.9 | air |  |
| 10 | 11.641 | 1.34 | 1.92286 / 18.9 | element 6 |
| 11 | 55.351 | d11 | air |  |
| 12 | infinity | 0.8 | air | stop |
| 13 | 7.729 | 2.91 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -96.38 | 1.14 | air |  |
| 15 | 15.548 | 0.6 | 1.80518 / 25.4 | element 8 |
| 16 | 6.869 | 0.76 | air |  |
| 17 | 11.643 | 2.08 | 1.58313 / 59.4 | element 9, asphere |
| 18 | 101.482 | d18 | air |  |
| 19 | 16.479 | 1.7 | 1.7725 / 49.6 | element 10 |
| 20 | -15.999 | 0.4 | 2.14352 / 17.8 | element 11 |
| 21 | -34.189 | d21 | air |  |
| 22 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0.522124 | -3.33506E-04 | -4.12115E-06 | -1.7687E-07 |
| 17 | -2.05164 | 3.38348E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.37 | mm | 0.0175 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.94 | mm | 0.0318 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 27.26 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.02 | mm | 0.0441 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.42 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 47.83 | mm | 0.191 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.52 | mm | 0.0261 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.69 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.15505): the printed height is that without distortion.
