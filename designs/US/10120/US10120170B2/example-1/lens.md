# Zoom lens, 11 elements, 9.06 to 35.69 mm, f/1.85 to 2.88

- lens: US10120170B2/example-1
- source: US10120170B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.06 to 35.69
- f_number: 1.85 to 2.88
- half_field_deg: 35.52 to 12.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 4 aspheric surfaces. The focal length is 9.06 to 35.69
mm at f/1.85 to 2.88, with a half field of 35.52 to 12.46 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.06 | 1.85 | 35.52 | 0.31 | 12.26 | 5.34 | 8.38 | 1.4 | 8.9 |
| 2 | 16.39 | 2.54 | 25.03 | 4.81 | 3.51 | 4.39 | 7.6 | 2.95 | 13.3 |
| 3 | 35.69 | 2.88 | 12.46 | 15.34 | 0.7 | 0.31 | 6.58 | 10.04 | 12.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.903 | 0.85 | 1.94595 / 18 | element 1 |
| 2 | 23.697 | 3.39 | 1.8042 / 46.5 | element 2 |
| 3 | 239.525 | d3 | air |  |
| 4 | 104.318 | 0.67 | 1.7725 / 49.6 | element 3 |
| 5 | 9.356 | 4.75 | air |  |
| 6 | -18.059 | 0.4 | 1.76802 / 49.2 | element 4, asphere |
| 7 | 116.691 | 0.1 | air |  |
| 8 | 30.603 | 1.2 | 1.95906 / 17.5 | element 5 |
| 9 | 717.339 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 15.47 | 2.65 | 1.76802 / 49.2 | element 6, asphere |
| 12 | -45.132 | 0.1 | air | asphere |
| 13 | 11.775 | 2.52 | 1.83481 / 42.7 | element 7 |
| 14 | 230.169 | 0.45 | 1.85478 / 24.8 | element 8 |
| 15 | 8.338 | d15 | air |  |
| 16 | 30.731 | 2.88 | 1.497 / 81.5 | element 9 |
| 17 | -17.952 | d17 | air |  |
| 18 | -22.355 | 0.4 | 1.85135 / 40.1 | element 10 |
| 19 | 444.58 | 0.1 | air | asphere |
| 20 | 21.426 | 1.94 | 1.63854 / 55.4 | element 11 |
| 21 | -542.945 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.29119E-05 | 8.28299E-08 | -1.2026E-08 | 1.04155E-10 |
| 11 | 0 | -4.42389E-05 | 1.20948E-07 | 0 | 0 |
| 12 | 0 | 1.80026E-05 | 3.00368E-07 | -3.24113E-09 | 2.62387E-11 |
| 19 | 0 | 5.63992E-05 | -4.35159E-08 | -9.87071E-10 | 8.77351E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.06 | mm | 0.0362 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.52 deg, position 1 | 6.47 | mm | 0.129 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 16.39 | mm | 0.0656 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.3 | mm | 0.0532 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.03 deg, position 2 | 7.65 | mm | 0.153 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 35.69 | mm | 0.143 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.46 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.55596), `ih_2` (calculated 7.30176), `ih_3` (calculated
  8.05141): the printed height is that without distortion.
