# Zoom lens, 14 elements, 9.29 to 17.45 mm, f/4.12

- lens: US12360349B2/example-3
- source: US12360349B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.29 to 17.45
- f_number: 4.12
- half_field_deg: 63.94 to 51.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 14 elements and 3 aspheric surfaces. The focal length is 9.29 to 17.45 mm at
f/4.12, with a half field of 63.94 to 51.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d22 | d24 |
|---|---|---|---|---|---|---|
| 1 | 9.29 | 4.12 | 63.94 | 20.2 | 2.53 | 16.71 |
| 2 | 13.3 | 4.12 | 56.38 | 8.4 | 4.9 | 19.85 |
| 3 | 17.45 | 4.12 | 51.11 | 1.84 | 7.27 | 23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.524 | 2 | 1.7949 / 47.8 | element 1, asphere |
| 2 | 18.041 | 5.22 | air | asphere |
| 3 | 27.945 | 1.2 | 2.001 / 29.1 | element 2 |
| 4 | 14.785 | 5.44 | air |  |
| 5 | 40.461 | 1 | 1.72916 / 54.7 | element 3 |
| 6 | 16.136 | 6.21 | air |  |
| 7 | -32.454 | 0.8 | 1.497 / 81.5 | element 4 |
| 8 | 21.581 | 0.2 | air |  |
| 9 | 21.295 | 5.64 | 1.74171 / 35.7 | element 5 |
| 10 | -54.446 | d10 | air |  |
| 11 | infinity | 1.29 | air | stop |
| 12 | 17.175 | 1 | 1.98612 / 16.5 | element 6 |
| 13 | 12.309 | 5.39 | 1.51742 / 52.4 | element 7 |
| 14 | -16.21 | 1 | 1.90043 / 37.4 | element 8 |
| 15 | 13.455 | 5.9 | 1.8081 / 22.8 | element 9 |
| 16 | -33.138 | 0.15 | air |  |
| 17 | 14.137 | 1.2 | 2.0509 / 26.9 | element 10 |
| 18 | 10.995 | 8 | 1.497 / 81.5 | element 11 |
| 19 | -39.495 | 0.15 | air |  |
| 20 | 22.991 | 1.2 | 1.95375 / 32.3 | element 12 |
| 21 | 9.977 | 11.97 | 1.43875 / 94.7 | element 13 |
| 22 | -106.448 | d22 | air |  |
| 23 | 55.339 | 1.2 | 2.001 / 29.1 | element 14, asphere |
| 24 | 29.465 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.92621E-05 | -1.86286E-08 | -8.89542E-11 | 4.12893E-13 | -5.43799E-16 | 2.32884E-19 |
| 2 | -3.02767 | 6.83449E-05 | -8.55642E-08 | 7.17943E-10 | -6.79416E-12 | 2.8484E-14 | -3.8625E-17 |
| 23 | 0 | -3.68849E-05 | 9.41564E-09 | 1.1434E-09 | -1.58117E-11 | 8.24714E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.29 | mm | 0.0372 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.71 | mm | 0.0668 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 63.94 deg, position 1 | 19 | mm | 0.38 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 13.3 | mm | 0.0532 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.85 | mm | 0.0794 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 56.38 deg, position 2 | 20 | mm | 0.4 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 17.45 | mm | 0.0698 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23 | mm | 0.092 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 51.11 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 16.7334), `ih_3` (calculated 23.9216): the printed height
  is that without distortion.
